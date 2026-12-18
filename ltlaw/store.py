"""Where the downloaded pages are kept.

The pages are large (about 0.1-2 MB each) and are not in git: the repository keeps their SHA-256
(data/raw/<id>.json and the like) and the lists of editions. The pages themselves may live in
another folder, and are stored gzip-compressed (about 8 times smaller).

The folder is, in this order: the LTLAW_PAGES environment variable, the one line of
<data_dir>/pages.path (a local file, not in git), or <data_dir> itself.

A page is always addressed by its plain name (.../raw/<id>.html). It is read from <name>.gz when
that exists, otherwise from <name>; new pages are written compressed. The recorded SHA-256 is that
of the bytes the server sent, never of the compressed file.

usage: python -I run.py store copy  <data_dir> <pages_dir>   compress every page into pages_dir, compare each copy with the original
       python -I run.py store drop  <data_dir>               remove the originals in data_dir whose copy in the pages folder is identical
       python -I run.py store check <data_dir>               unpack every page and compare it with its recorded SHA-256
       python -I run.py store hashes <data_dir>              record the SHA-256 of edition pages that have none yet (as stored now)

An edition page has no .json of its own: its SHA-256 is one entry in <data_dir>/editions/<law>/sha256.json.
An edition made from a file (office.py) keeps that file beside its page; the file's SHA-256 is in the law's converted.json.
"""
import gzip
import hashlib
import json
import os
import sys

SUBS = ("raw", "editions", "secondary", "acts")
_roots = {}


def root(data_dir):
    r = os.environ.get("LTLAW_PAGES")
    if not r:
        p = os.path.join(data_dir, "pages.path")
        if p not in _roots:
            _roots[p] = open(p, encoding="utf-8").read().strip() if os.path.exists(p) else ""
        r = _roots[p]
    if r and not os.path.isdir(r):
        # an unplugged or renamed drive must not look like "nothing has been downloaded yet"
        raise FileNotFoundError(f"pages folder not found: {r} (set in LTLAW_PAGES or {data_dir}/pages.path)")
    return r or data_dir


def page(data_dir, *parts):
    """Plain path of a page (no .gz); pass it to has / read / text / save."""
    return os.path.join(root(data_dir), *parts)


def has(p):
    return os.path.exists(p + ".gz") or os.path.exists(p)


def read(p):
    if os.path.exists(p + ".gz"):
        with gzip.open(p + ".gz", "rb") as f:
            return f.read()
    with open(p, "rb") as f:
        return f.read()


def text(p, errors="strict"):
    """Exactly what open(p, encoding="utf-8", errors=errors).read() gives for the unpacked page, line ends included."""
    if os.path.exists(p + ".gz"):
        with gzip.open(p + ".gz", "rt", encoding="utf-8", errors=errors) as f:
            return f.read()
    with open(p, encoding="utf-8", errors=errors) as f:
        return f.read()


def save(p, raw):
    """Write compressed, read it back, and only then give it its name: a broken download never looks like a page."""
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".gz.part"
    with open(tmp, "wb") as f, gzip.GzipFile(filename="", mode="wb", fileobj=f, mtime=0) as g:
        g.write(raw)
    with gzip.open(tmp, "rb") as f:
        if f.read() != raw:
            os.remove(tmp)
            raise OSError(f"compressed copy differs from the page: {p}")
    os.replace(tmp, p + ".gz")


def write_json(p, obj, **kw):
    """Write beside the file, then rename: a shutdown in the middle leaves the old file or the new one, never half of one."""
    with open(p + ".part", "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, **kw)
    os.replace(p + ".part", p)


def read_json(p):
    """The content; None when the file is missing or cut off (the computer went down while it was being written)."""
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, ValueError):
        return None


def sha_list(data_dir, law_dir):
    p = os.path.join(data_dir, "editions", law_dir, "sha256.json")
    return p, (read_json(p) or {})


def note_sha(data_dir, law_dir, eid, raw):
    p, d = sha_list(data_dir, law_dir)
    d[eid] = hashlib.sha256(raw).hexdigest()
    write_json(p, d, indent=0, sort_keys=True)


def hashes(data_dir):
    """Record the hash of every stored edition page that has none: pages downloaded before hashes were recorded, and
    pages whose hash was lost when a download was cut short. A page gets its name only after the stored copy was
    compared with what the server sent (save), so this is the hash of the server's bytes unless the file was altered since."""
    base, n = os.path.join(root(data_dir), "editions"), 0
    for law_dir in sorted(os.listdir(base)):
        _, have = sha_list(data_dir, law_dir)
        for fn in sorted(os.listdir(os.path.join(base, law_dir))):
            eid = fn[:-8] if fn.endswith(".html.gz") else fn[:-5] if fn.endswith(".html") else None
            if eid and eid not in have:
                note_sha(data_dir, law_dir, eid, read(os.path.join(base, law_dir, eid + ".html")))
                n += 1
    print(f"recorded {n} edition hashes")
    return n


def originals(data_dir):
    for sub in SUBS:
        for d, _, files in os.walk(os.path.join(data_dir, sub)):
            for fn in sorted(files):
                if fn.endswith(".html"):
                    yield os.path.join(d, fn)


def copy(data_dir, dest):
    dest = os.path.abspath(dest)
    os.makedirs(dest, exist_ok=True)
    n = plain = packed = 0
    for src in originals(data_dir):
        dst = os.path.join(dest, os.path.relpath(src, data_dir))
        with open(src, "rb") as f:
            raw = f.read()
        if not (os.path.exists(dst + ".gz") and read(dst) == raw):
            save(dst, raw)
        n, plain, packed = n + 1, plain + len(raw), packed + os.path.getsize(dst + ".gz")
    with open(os.path.join(data_dir, "pages.path"), "w", encoding="utf-8") as f:
        f.write(dest + "\n")
    print(f"copied and compared: {n} pages, {plain / 2**20:.0f} MB -> {packed / 2**20:.0f} MB in {dest}")


def drop(data_dir):
    dest = root(data_dir)
    if os.path.abspath(dest) == os.path.abspath(data_dir):
        raise SystemExit("pages folder is data_dir itself: nothing to drop")
    n = kept = freed = 0
    for src in list(originals(data_dir)):
        dst = os.path.join(dest, os.path.relpath(src, data_dir))
        with open(src, "rb") as f:
            raw = f.read()
        if os.path.exists(dst + ".gz") and read(dst) == raw:
            os.remove(src)
            n, freed = n + 1, freed + len(raw)
        else:
            kept += 1
    print(f"removed {n} originals ({freed / 2**20:.0f} MB); kept {kept} without an identical copy")


def check(data_dir):
    dest, n, hashed, bad, sources = root(data_dir), 0, 0, [], 0
    for sub in SUBS:
        for d, _, files in os.walk(os.path.join(dest, sub)):
            conv = read_json(os.path.join(data_dir, "editions", os.path.basename(d), "converted.json")) if sub == "editions" else None
            for rec in (conv or {}).values():  # the files some editions were made from
                try:
                    ok = hashlib.sha256(read(os.path.join(d, rec["file"]))).hexdigest() == rec["source_sha256"]
                except (OSError, EOFError):
                    ok = False
                sources += 1
                if not ok:
                    bad.append((os.path.join(d, rec["file"]), "source file missing or changed"))
            for fn in sorted(files):
                if not fn.endswith((".html", ".html.gz")):
                    continue
                p = os.path.join(d, fn[:-3] if fn.endswith(".gz") else fn)
                try:
                    raw = read(p)  # gzip checks its own CRC here
                except (OSError, EOFError) as e:
                    bad.append((p, type(e).__name__))
                    continue
                n += 1
                side = os.path.join(data_dir, os.path.relpath(p, dest))[:-5] + ".json"
                if sub == "editions":
                    want = sha_list(data_dir, os.path.basename(d))[1].get(os.path.basename(p)[:-5])
                else:
                    want = (read_json(side) or {}).get("sha256")
                if want:
                    hashed += 1
                    if hashlib.sha256(raw).hexdigest() != want:
                        bad.append((p, "sha256 differs"))
    print(f"{n} pages readable in {dest}; {hashed} compared with a recorded SHA-256; {len(bad)} bad"
          + (f"; {sources} source files of converted editions compared" if sources else ""))
    for p, why in bad:
        print("BAD", why, p)
    return not bad


if __name__ == "__main__":
    ok = {"copy": copy, "drop": drop, "check": check, "hashes": hashes}[sys.argv[1]](*sys.argv[2:])
    sys.exit(0 if ok is not False else 1)
