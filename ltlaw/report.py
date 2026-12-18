"""Human-readable report of one run, for the lawyer: every strong finding with its sentence, target and history.

usage: python -I run.py report <run_dir>          -> <run_dir>/report.md

Nothing is decided here: the report only prints what findings.jsonl, history.jsonl and metrics.json already hold.
"""
import collections
import json
import os
import sys

URL = "https://www.e-tar.lt/portal/lt/legalAct/{}/asr"
STATUS = {"repealed": "neteko galios", "repealed_section": "neteko galios visas skirsnis (skyrius)",
          "missing": "galiojančioje redakcijoje tokio vieneto nėra"}
VERDICT = {
    "broke_later": "nuoroda parašyta, kai tikslas dar galiojo; nutrūko nuo {broken_since}",
    "born_broken": "nuoroda atsirado jau po to, kai tikslo nebebuvo (tikslo nėra nuo {target_gone_since}, nuoroda pirmą kartą matoma redakcijoje nuo {reference_first_seen})",
    "removed_without_placeholder": "tikslas buvo iki {removed_on}, tada dingo be žymos „neteko galios“ (dažniausiai – įstatymas išdėstytas nauja redakcija); nuoroda liko",
    "never_existed": "tikslo nėra nė vienoje iš {editions_read} perskaitytų ankstesnių redakcijų (iš viso {editions_total})",
    "not_yet_in_force": "tikslas atsiras tik nuo {in_force_from} (būsima redakcija jau paskelbta) – šiandien nuoroda rodo į tuščią vietą",
    "no_editions": "įstatymas neturi suvestinių redakcijų sąrašo – istorija nepatikrinta",
    "reference_not_traced": "nuorodos ankstesnėse redakcijose rasti nepavyko – istorija neaiški",
    "no_date": "nėra datos – istorija nepatikrinta",
    "error": "istorijos patikra nepavyko ({error})",
}


def place(at):
    s = f"{at['art']} str."
    if at.get("part"):
        s += f" {at['part']} d."
    if at.get("point"):
        s += f" {at['point']} p."
    return s


def excerpt(f, width=170):
    q = (f.get("quote") or "").replace("\n", " ")
    i = max(q.find((f.get("ref") or f.get("text") or "")[:25]), 0)
    a, b = max(0, i - width // 2), min(len(q), i + width)
    return ("…" if a else "") + q[a:b].strip() + ("…" if b < len(q) else "")


def short(title):
    return title.replace("Lietuvos Respublikos ", "")


def main(run_dir):
    fs = [json.loads(l) for l in open(f"{run_dir}/findings.jsonl", encoding="utf-8")]
    metrics = json.load(open(f"{run_dir}/metrics.json", encoding="utf-8"))
    manifest = json.load(open(f"{run_dir}/manifest.json", encoding="utf-8"))
    hist = {}
    if os.path.exists(f"{run_dir}/history.jsonl"):
        hist = {json.loads(l)["id"]: json.loads(l) for l in open(f"{run_dir}/history.jsonl", encoding="utf-8")}
    t = metrics["tally"]
    out = [f"# Radinių ataskaita: `{os.path.basename(os.path.normpath(run_dir))}`", "",
           f"Paleista {manifest['created']}, dalis `{manifest['split']}`, įstatymų {t['laws']}. "
           f"Nuorodų rasta {t['refs']}, iš jų patikrinta {t['outcome_checked']} "
           f"({100 * t['outcome_checked'] / max(1, t['refs']):.1f} %). "
           "**Nė vienas radinys nėra teisininko patvirtintas** – tai mašinos išvada apie oficialų tekstą.", "",
           "## Suvestinė", "", "| Klasė | tvirtas | kandidatas | informacinis |", "|---|---|---|---|"]
    by = collections.Counter((f["class"], f["tier"]) for f in fs)
    for k in sorted({c for c, _ in by}):
        out.append(f"| {k} | {by[k, 'strong'] or ''} | {by[k, 'candidate'] or ''} | {by[k, 'info'] or ''} |")
    ahead = [f for f in fs if f["tier"] == "strong" and hist.get(f["id"], {}).get("verdict") == "not_yet_in_force"]
    strong = [f for f in fs if f["tier"] == "strong" and f["class"][0] in "AC" and f not in ahead]
    if ahead:
        out += ["", f"Iš tvirtų išskirti {len(ahead)} radiniai, kurių tikslas yra tik dar neįsigaliojusioje redakcijoje (nuoroda „į priekį“, atskira grupė)."]
    vc = collections.Counter(hist.get(f["id"], {}).get("verdict", "nepatikrinta") for f in strong)
    out += ["", "## Tvirti nuorodų radiniai (A ir C klasės)", "",
            "Istorijos išvados: " + ", ".join(f"{k} – {v}" for k, v in vc.most_common()) + ".", ""]
    for n, f in enumerate(strong, 1):
        h = hist.get(f["id"], {})
        st = STATUS.get(f["status"], f["status"]) + (f" nuo {f['repealed_from']}" if f.get("repealed_from") and f["status"] != "missing" else "")
        v = VERDICT.get(h.get("verdict"), "istorija nepatikrinta")
        try:
            v = v.format(**h)
        except KeyError:
            pass
        out += [f"### {n}. [{f['class']}] {short(f['law'])}, {place(f['at'])}", "",
                f"- **Tekstas:** „{excerpt(f)}“",
                f"- **Nuoroda:** `{f['ref']}` → {short(f['target_law']) if f['target_doc'] != f['doc'] else 'tas pats įstatymas'}, **{f['target']}{' str.' if f['level'] == 'article' else ''}** – {st}",
                f"- **Istorija:** {v}" + (f"; būsimoje redakcijoje nuo {h['reference_gone_from']} nuorodos nebėra" if h.get("reference_gone_from") else ""),
                ]
        if f.get("hint_lost_superscript"):
            out.append(f"- **Tikėtina priežastis:** pamestas viršutinis indeksas – turėtų būti `{f['hint_lost_superscript']}`")
        out.append(f"- **Šaltinis:** [cituojantis]({URL.format(f['doc'])})" + (f", [cituojamas]({URL.format(f['target_doc'])})" if f["target_doc"] != f["doc"] else "") + f" · id `{f['id']}`")
        out.append("")
    other = [f for f in fs if f["class"] in ("E1", "G1")]
    out += ["## Kiti radiniai, kuriuos verta pažiūrėti akimis", ""]
    for f in other:
        if f["class"] == "E1":
            out.append(f"- **E1 (neįmanoma data)** {short(f['law'])[:90]}, {place(f['at'])}: „{f['text']}“ · [tekstas]({f['url']})")
        else:
            h = f.get("host") or {}
            where = f"{h.get('art')} str." + (f" {h['part']} d." if h.get("part") else "") if h else ""
            what = {"article": "straipsnio", "part": "dalies", "point": "punkto"}[f["level"]]
            nums = f.get("num") or ", ".join(f.get("duplicates") or [])
            out.append(f"- **G1 (numeris pakartotas)** {short(f['law'])[:90]}: {where} {what} numeris {nums} išspausdintas du kartus{' (viena kopija – tik žyma „neteko galios“)' if f.get('copy_is_only_a_repeal_mark') else ''} · [tekstas]({f['url']})".replace(":  ", ": "))
    cand = collections.Counter()
    for f in fs:
        if f["tier"] == "candidate":
            for w in f.get("weak") or ["(be priežasties)"]:
                cand[f["class"], w] += 1
    out += ["", "## Kandidatai: kodėl mašina jų nelaiko tvirtais", "", "| Klasė | priežastis | kiek |", "|---|---|---|"]
    out += [f"| {c} | `{w}` | {n} |" for (c, w), n in sorted(cand.items(), key=lambda x: (x[0][0], -x[1]))]
    out += ["", "## Kas liko nepatikrinta", "", "| Priežastis | nuorodų |", "|---|---|"]
    out += [f"| `{k[8:]}` | {v} |" for k, v in sorted(t.items(), key=lambda x: -x[1]) if k.startswith("outcome_") and k != "outcome_checked"]
    open(f"{run_dir}/report.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("report:", f"{run_dir}/report.md", "strong:", len(strong))


if __name__ == "__main__":
    main(sys.argv[1])
