"""Tiny helper for the data.gov.lt (Spinta) legal acts API."""
import json, sys, urllib.request, urllib.parse, time

BASE = "https://get.data.gov.lt/datasets/gov/lrsk/teises_aktai"


def get(model, query, retries=3, timeout=120):
    url = f"{BASE}/{model}?{urllib.parse.quote(query, safe='()=&,._-:*')}"
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "research-script"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8"))["_data"]
        except Exception as e:  # noqa
            last = e
            time.sleep(2 * (i + 1))
    raise last


def q(s):
    return '"' + s.replace('"', '\\"') + '"'
