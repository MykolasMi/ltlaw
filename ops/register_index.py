"""SQLite index over the local copy of the register open data (ops/fetch_register.py).

Usage:  python -I ops/register_index.py <copy_dir>

Writes <copy_dir>/index.sqlite with one row per act, consolidated edition and annex:
all metadata, the text length, and where the text is (shard file and line number).
Texts stay in the gz shards. Rebuilt from scratch on every run (written to a temp name first).
Outside the frozen tool; changes none of its rules.
"""
import gzip
import json
import os
import re
import sqlite3
import sys
import time

AMEND = re.compile(r"pakeitim|papildym|netekusi\w* galios|galiojimo sustabdym|išdėstym\w* nauja redakcija", re.I)

DOK = ["dokumento_id", "vda_id", "pavadinimas", "rusis", "dok_grupe", "galioj_busena", "dok_busena", "pobudis",
       "priemusi_inst", "parengusi_inst", "tar_kodas", "atv_dok_nr", "priimtas", "registracija", "paskelbta_tar",
       "isigalioja", "negalioja", "pakeista", "es_teises_aktas", "ar_nacionalinis", "nuoroda"]
SUV = ["dokumento_id", "suvestines_id", "galioja_nuo", "galioja_iki", "suv_duom_atnaujinimas", "nuoroda"]
PRI = ["priedo_id", "dokumento_id", "priedo_pav", "failo_pletinys", "priedo_url", "atnaujinimo_data"]


def shards(copy, table):
    d = os.path.join(copy, table)
    with open(os.path.join(d, "manifest.jsonl"), encoding="utf-8") as f:
        for ln in f:
            if ln.strip():
                name = json.loads(ln)["file"]
                with gzip.open(os.path.join(d, name), "rt", encoding="utf-8") as g:
                    for i, row in enumerate(g):
                        yield name, i, json.loads(row)


def val(v):
    return v if isinstance(v, (str, int, float)) or v is None else json.dumps(v, ensure_ascii=False)


def load(db, copy, table, sql_table, fields, text_field, extra=None):
    cols = fields + ["text_len", "shard", "line"] + (["amending"] if extra else [])
    db.execute(f"create table {sql_table} ({', '.join(cols)})")
    ins = f"insert into {sql_table} values ({', '.join('?' * len(cols))})"
    batch, n, t0 = [], 0, time.time()
    for name, i, r in shards(copy, table):
        row = [val(r.get(f)) for f in fields] + [len((r.get(text_field) or "").encode("utf-8")), name, i]
        if extra:
            row.append(extra(r))
        batch.append(row)
        if len(batch) >= 20000:
            db.executemany(ins, batch)
            n += len(batch)
            batch = []
    db.executemany(ins, batch)
    n += len(batch)
    db.commit()
    print(f"{sql_table}: {n} rows, {time.time() - t0:.0f} s", flush=True)


def main():
    copy = sys.argv[1]
    sys.stdout.reconfigure(encoding="utf-8")
    final = os.path.join(copy, "index.sqlite")
    tmp = final + ".tmp"
    if os.path.exists(tmp):
        os.remove(tmp)
    db = sqlite3.connect(tmp)
    db.execute("pragma journal_mode=off")
    db.execute("pragma synchronous=off")
    load(db, copy, "Dokumentas", "dok", DOK, "tekstas_lt",
         extra=lambda r: int(bool(AMEND.search(r.get("pavadinimas") or ""))))
    load(db, copy, "Suvestine", "suv", SUV, "tekstas_lt")
    load(db, copy, "Priedas", "pri", PRI, "priedo_tekstas")
    for stmt in ("create index dok_id on dok(dokumento_id)", "create index dok_nr on dok(atv_dok_nr)",
                 "create index dok_kind on dok(rusis, galioj_busena)", "create index suv_id on suv(dokumento_id)",
                 "create index pri_id on pri(dokumento_id)"):
        db.execute(stmt)
    db.commit()
    db.close()
    os.replace(tmp, final)
    print("index written:", final, f"{os.path.getsize(final) / 2 ** 20:.0f} MB")


if __name__ == "__main__":
    main()
