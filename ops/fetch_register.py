"""Resumable copy of the Teises aktu registras open data to a local folder.

Source: https://get.data.gov.lt/datasets/gov/lrsk/teises_aktai (CC BY 4.0), tables
Dokumentas (acts with flat text), Suvestine (consolidated editions), Priedas (annex texts).

Usage:
    python -I ops/fetch_register.py <target_dir> [--models A,B] [--page N] [--max-shards N]

Safe to kill at any moment: a shard is written to *.tmp and renamed when complete, and
state.json is replaced atomically after every shard. Running the same command again continues
from the last complete shard. A file named STOP in <target_dir> stops the run after the
current shard. One request at a time, a pause between requests, stop after 5 failures in a row.

This helper is outside the frozen tool and changes none of its rules.
"""
import argparse
import gzip
import hashlib
import json
import os
import shutil
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://get.data.gov.lt/datasets/gov/lrsk/teises_aktai"
UA = "research-script"
MODELS = ["Dokumentas", "Suvestine", "Priedas"]
PAGE = {"Dokumentas": 1000, "Suvestine": 500, "Priedas": 1000}
PAUSE = 1.0
MIN_FREE_GB = 5
MAX_FAILS = 5


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S")


def fetch(model, query, timeout=600):
    url = f"{BASE}/{model}?{urllib.parse.quote(query, safe='()=&,._-:*<>')}"
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def count(model):
    return json.loads(fetch(model, "count()", timeout=180).decode("utf-8"))["_data"][0]["count()"]


class Run:
    def __init__(self, root):
        self.root = root
        os.makedirs(root, exist_ok=True)
        self.state_path = os.path.join(root, "state.json")
        if os.path.exists(self.state_path):
            with open(self.state_path, encoding="utf-8") as f:
                self.state = json.load(f)
        else:
            self.state = {"source": BASE, "started_at": now(), "models": {}}
            self.save()

    def save(self):
        tmp = self.state_path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.state, f, ensure_ascii=False, indent=1)
        os.replace(tmp, self.state_path)

    def log(self, msg):
        line = f"{now()} {msg}"
        print(line, flush=True)
        with open(os.path.join(self.root, "progress.log"), "a", encoding="utf-8") as f:
            f.write(line + "\n")

    def trim_manifest(self, path, keep):
        """Drop manifest lines of shards the state does not know as complete."""
        if not os.path.exists(path):
            return
        with open(path, encoding="utf-8") as f:
            lines = [ln for ln in f if ln.strip()]
        good = [ln for ln in lines if json.loads(ln)["shard"] < keep]
        if len(good) != len(lines):
            with open(path + ".tmp", "w", encoding="utf-8") as f:
                f.writelines(good)
            os.replace(path + ".tmp", path)

    def model(self, name, page, max_shards):
        st = self.state["models"].setdefault(
            name, {"last_id": None, "rows": 0, "shards": 0, "bytes_raw": 0, "bytes_gz": 0, "done": False})
        if st["done"]:
            return True
        d = os.path.join(self.root, name)
        os.makedirs(d, exist_ok=True)
        for f in os.listdir(d):
            if f.endswith(".tmp"):
                os.remove(os.path.join(d, f))
        manifest = os.path.join(d, "manifest.jsonl")
        self.trim_manifest(manifest, st["shards"])
        if "total_at_start" not in st:
            st["total_at_start"] = count(name)
            st["started_at"] = now()
            self.save()
            time.sleep(PAUSE)
        self.log(f"{name}: start at shard {st['shards']}, rows {st['rows']} of {st['total_at_start']}")
        fails, size, made = 0, page, 0
        while True:
            if os.path.exists(os.path.join(self.root, "STOP")):
                self.log("STOP file found, stopping")
                return False
            if shutil.disk_usage(self.root).free < MIN_FREE_GB * 2 ** 30:
                self.log(f"less than {MIN_FREE_GB} GB free, stopping")
                return False
            if max_shards and made >= max_shards:
                return False
            q = "sort(_id)" + (f'&_id>"{st["last_id"]}"' if st["last_id"] else "") + f"&limit({size})"
            t0 = time.time()
            try:
                rows = json.loads(fetch(name, q).decode("utf-8"))["_data"]
            except Exception as e:  # network, timeout, server error, bad JSON
                fails += 1
                self.log(f"{name}: failure {fails}/{MAX_FAILS} (page {size}): {type(e).__name__} {str(e)[:120]}")
                if fails >= MAX_FAILS:
                    self.log("too many failures in a row, stopping")
                    return False
                size = max(50, size // 2)
                time.sleep(min(300, 5 * 3 ** (fails - 1)))
                continue
            fails = 0
            if not rows:
                st["done"] = True
                st["finished_at"] = now()
                self.save()
                self.log(f"{name}: DONE, rows {st['rows']} (count at start {st['total_at_start']})")
                return True
            fname = f"part-{st['shards']:05d}.jsonl.gz"
            tmp = os.path.join(d, fname + ".tmp")
            nraw = 0
            with open(tmp, "wb") as fh:
                with gzip.GzipFile(filename="", fileobj=fh, mode="wb", compresslevel=6, mtime=0) as gz:
                    for r in rows:
                        line = (json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
                        nraw += len(line)
                        gz.write(line)
            h = hashlib.sha256()
            with open(tmp, "rb") as fh:
                for chunk in iter(lambda: fh.read(1 << 20), b""):
                    h.update(chunk)
            ngz = os.path.getsize(tmp)
            os.replace(tmp, os.path.join(d, fname))
            with open(manifest, "a", encoding="utf-8") as f:
                f.write(json.dumps({"shard": st["shards"], "file": fname, "rows": len(rows),
                                    "first_id": rows[0]["_id"], "last_id": rows[-1]["_id"],
                                    "bytes_raw": nraw, "bytes_gz": ngz, "sha256": h.hexdigest(),
                                    "fetched_at": now()}) + "\n")
            st["last_id"] = rows[-1]["_id"]
            st["rows"] += len(rows)
            st["shards"] += 1
            st["bytes_raw"] += nraw
            st["bytes_gz"] += ngz
            self.save()
            made += 1
            self.log(f"{name}: shard {st['shards'] - 1} rows {st['rows']}/{st['total_at_start']} "
                     f"raw {st['bytes_raw'] / 2 ** 30:.2f} GB gz {st['bytes_gz'] / 2 ** 30:.2f} GB "
                     f"({time.time() - t0:.1f} s)")
            size = min(page, size * 2)
            time.sleep(PAUSE)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--models", default=",".join(MODELS))
    ap.add_argument("--page", type=int, default=0)
    ap.add_argument("--max-shards", type=int, default=0)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    run = Run(a.target)
    ok = True
    for m in a.models.split(","):
        if not run.model(m, a.page or PAGE[m], a.max_shards):
            ok = False
            break
    if ok and all(run.state["models"].get(m, {}).get("done") for m in MODELS):
        for m in MODELS:
            run.state["models"][m]["count_at_end"] = count(m)
            time.sleep(PAUSE)
        run.state["finished_at"] = now()
        run.save()
        run.log("ALL DONE")
    sys.exit(0 if ok else 2)


if __name__ == "__main__":
    main()
