"""Polite, cached download of the official formatted text from e-tar.lt.

One law = two requests (portal page, then the edition it embeds). Every file is
stored once with its SHA-256, so a run can be repeated on exactly the same bytes.
"""
import hashlib
import json
import os
import re
import time
import urllib.request

from . import store

BASE = "https://www.e-tar.lt"
UA = "Mozilla/5.0 (compatible; ltlaw-research/0.1)"
DELAY = 2.0  # seconds between requests, for every download (also the ones a check makes on demand)
_last = [0.0]


def _get(url):
    wait = DELAY - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return r.read()
    finally:
        _last[0] = time.time()


def fname(doc_id):
    return doc_id.replace(".", "_")


def fetch_law(doc_id, data_dir, sub="raw", refresh=False):
    """Return (html_text, meta). meta: doc_id, kind (suvestine|original), edition_url, sha256, fetched_at.

    The page goes to the page store (store.py); meta stays in <data_dir>/<sub>/<id>.json.
    When the edition in force has no page and the register offers it only as a file, the page is made from that
    file (office.py) and meta says so (converted_from): the adopted text never stands in for it in silence."""
    os.makedirs(os.path.join(data_dir, sub), exist_ok=True)
    hp = store.page(data_dir, sub, fname(doc_id) + ".html")
    mp = os.path.join(data_dir, sub, fname(doc_id) + ".json")
    meta = store.read_json(mp)
    if store.has(hp) and meta is not None and not refresh:
        return store.text(hp), meta
    page = _get(f"{BASE}/portal/lt/legalAct/{doc_id}/asr").decode("utf-8", "replace")
    m = re.search(r'<iframe id="legalActFrame" src="([^"]+)"', page)
    kind, extra, raw = "suvestine", {}, None
    if not m or "actualedition" not in m.group(1):
        from . import office  # imported here: office.py itself uses this module
        eid, files, _ = office.offered(doc_id, None, page)
        if files:  # an edition is in force, but it has no page, only files
            rec = office.edition_from_file(doc_id, eid, data_dir, files)
            raw, url = store.read(store.page(data_dir, "editions", fname(doc_id), eid + ".html")), rec["url"]
            extra = {"edition": eid, "converted_from": rec["format"], "source_sha256": rec["source_sha256"]}
        else:
            page = _get(f"{BASE}/portal/lt/legalAct/{doc_id}").decode("utf-8", "replace")
            m = re.search(r'<iframe id="legalActFrame" src="([^"]+)"', page)
            kind = "original"
    if raw is None:
        if not m:
            raise RuntimeError(f"no text frame for {doc_id}")
        url = BASE + m.group(1)
        raw = _get(url)
    meta = {
        "doc_id": doc_id,
        "kind": kind,
        "edition_url": url,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "bytes": len(raw),
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        **extra,
    }
    store.save(hp, raw)
    store.write_json(mp, meta, ensure_ascii=False, indent=1)
    return raw.decode("utf-8", "replace"), meta
