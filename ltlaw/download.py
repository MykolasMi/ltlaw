"""Download the official text of every law in corpus.csv (resumable; dev laws first).

usage: python -I -m ltlaw.download <data_dir> [dev|test|all]
"""
import csv
import sys
import time

from .fetch import fetch_law


def main(data_dir, which="all"):
    rows = list(csv.DictReader(open(f"{data_dir}/corpus.csv", encoding="utf-8", newline="")))
    rows.sort(key=lambda r: (-int(r["forced_dev"]), r["split"], r["doc_id"]))
    if which != "all":
        rows = [r for r in rows if r["split"] == which]
    ok = fail = 0
    log = open(f"{data_dir}/download.log", "a", encoding="utf-8")
    for i, r in enumerate(rows):
        for attempt in (1, 2, 3):
            try:
                fetch_law(r["doc_id"], data_dir)
                ok += 1
                break
            except Exception as e:  # noqa: BLE001 - every failure is logged and counted, never hidden
                if attempt == 3:
                    fail += 1
                    log.write(f"{time.strftime('%H:%M:%S')}\tFAIL\t{r['doc_id']}\t{type(e).__name__}: {e}\n")
                    log.flush()
                else:
                    time.sleep(5 * attempt)
        if i % 50 == 0:
            log.write(f"{time.strftime('%H:%M:%S')}\tprogress\t{i + 1}/{len(rows)}\tok={ok}\tfail={fail}\n")
            log.flush()
    log.write(f"{time.strftime('%H:%M:%S')}\tDONE\t{which}\tok={ok}\tfail={fail}\n")
    print(f"done {which}: ok={ok} fail={fail}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
