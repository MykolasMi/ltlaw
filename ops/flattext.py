"""Plain paragraphs of a stored page, without the editors' remarks. Helper of ops/extra_checks.py.

Not part of the frozen tool (ltlaw/): it only reads its regular expressions and its page store.
A paragraph is {"t": text, "art": last article heading seen before it or "", "n": running number}."""
import re

import lxml.html as LH

from ltlaw import parse as P

ART_RE = re.compile(r"^(\d+(?:\^\d+)?(?:\.\d+)?)\s+straipsnis\b")
NOTE_RE = re.compile(r"^(?:Straipsnio|Skyriaus|Skirsnio|Dalies|Punkto|Priedo|Preambulės|Pastraipos|Įstatymo|Kodekso|Papunkčio|Pavadinimo|Statuto)"
                     r"(?:\s+\S+){0,3}\s+pakeitim(?:ai|as)\s*:|^Pakeitimai\s*:|^Papildyta\s|^Nauja(?:\s+\w+)?\s+redakcija\s+nuo|^Suvestinė redakcija|"
                     r"^TAR pastaba|^Įstatymas paskelbtas|^Neteko galios nuo|^KEISTA\b|^Redakcija\s+nuo", re.I)
ACT_LINE_RE = re.compile(r"^(?:\{#\w+\s*;\}\s*)?Nr\.\s*\S+\s*,\s*\d{4}-\d{2}-\d{2}")


def paragraphs(html_text):
    d = LH.fromstring(html_text)
    P._fix_sups(d)
    out, art, after_label = [], "", False
    for p in d.body.iter(*P.BLOCKS):
        if any(a.tag in P.BLOCKS for a in p.iterancestors()):
            continue
        t = P._ptext(p)
        if not t:
            continue
        n = len(re.sub(r"\s", "", t))
        note = P._italic_share(p, n) >= 0.9 or bool(NOTE_RE.match(t)) or bool(ACT_LINE_RE.match(t))
        if note and not (P.PLACEHOLDER_RE.match(t) or P.PART_PLACEHOLDER_RE.match(t)):
            continue
        m = ART_RE.match(t)
        if m:
            art = m.group(1)
        out.append({"t": t, "art": art, "n": len(out)})
    return out
