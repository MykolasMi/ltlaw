"""Read the structure of one law from the official e-tar.lt HTML.

e-tar wraps every structural unit in <div id="part_...">, nested section > article > part > point.
The parser trusts that tree but never silently: everything it could not place is counted in
law["anomalies"], and a second, independent count of article headings (flat scan of all
paragraphs) must agree with the tree, otherwise the law is marked structure_ok = False.

A page without the tree (old pages, editions taken from a file) is read from its paragraphs alone, by the
rules listed in OPT. Each rule was made and measured on the dev split against the tree (ltlaw/flatcheck.py),
and the same reading serves as a second opinion on pages that do have the tree (flatcheck.read).
"""
import re

from lxml import html as LH

ART_RE = re.compile(r"^(\d+(?:\.\d+)?)\s*(?:\^(\d+))?\s*straipsnis\b\.?\s*(.*)$", re.S)
PART_RE = re.compile(r"^(\d+)(?:\^(\d+))?\.(?!\d)\s*(.*)$", re.S)
POINT_RE = re.compile(r"^\.?(\d+)(?:\^(\d+))?\)\s*(.*)$", re.S)
REPEALED_RE = re.compile(r"^\W*neteko galios(?:\s+(?:nuo\s+)?(\d{4}-\d{2}-\d{2}))?", re.I)
SECTION_REPEALED_RE = re.compile(r"^(\S+)\s+(skirsnis|skyrius|dalis)\b\.?\s*neteko galios(?:\s+nuo\s+(\d{4}-\d{2}-\d{2}))?", re.I)
SECTION_REPEALED_ANY_RE = re.compile(r"(?:skirsnis|skyrius|dalis)\s+neteko galios(?:\s+nuo)?\s*(\d{4}-\d{2}-\d{2})?", re.I)
ACT_LINE_RE = re.compile(r"^Nr\.\s*(\S+?),\s*(\d{4}-\d{2}-\d{2})")
VERSION_RE = re.compile(r"Suvestinė redakcija nuo (\d{4}-\d{2}-\d{2})(?: iki (\d{4}-\d{2}-\d{2}))?")
NEW_WORDING_RE = re.compile(r"Nauja(?: \w+)? redakcija nuo (\d{4}-\d{2}-\d{2})")
FLAT_STOP_RE = re.compile(r"^(Skelbiu šį|Pakeitimai:|(Lietuvos )?Respublikos Prezident|Aukščiausiosios Tarybos Pirminink|_{6,})")
DOCID_RE = re.compile(r"documentId=([A-Za-z0-9.]+)")
# a few pages keep a heading or a whole line of the law in <h1>..<h6> or <pre> instead of <p>: all of them are paragraphs
BLOCKS = ("p", "h1", "h2", "h3", "h4", "h5", "h6", "pre")
_BLOCK_XP = "./*[" + " or ".join("self::" + b for b in BLOCKS) + "]"
# --- reading a page that has no block tree
# the heading of a chapter or section ("XI SKYRIUS", "Pirmasis skirsnis", "4 skyrius", "Bendroji dalis"): what follows is no part of the article before it
SECTION_HEAD_RE = re.compile(r"^(?:(?:[IVXLCDM]+(?:\^\d+)?|[^\W\d_]+(?:asis|ysis|oji))\s+(?:skyrius|skirsnis|dalis|knyga)|\d+(?:\^\d+)?\s+(?:skyrius|skirsnis))\b", re.I)
# the placeholder of a repealed part or point is written as an editorial remark (in italics), but it is a unit of the article, not a note
PLACEHOLDER_RE = re.compile(r"^\d+(?:\^\d+)?[.)]\s*\W*(?:neteko|netenka)\s+galios", re.I)
PART_PLACEHOLDER_RE = re.compile(r"^\d+(?:\^\d+)?\s+straipsnio\s+\d+(?:\^\d+)?\s+dalis\s+(?:neteko|netenka)\s+galios", re.I)
# a part of a law starts with a capital letter, a number or a quotation mark; a paragraph that starts with a small letter
# or a dash ("baudžiamas ...", "– užtraukia baudą ...", "a) ...") goes on with what is before it
LOWER_START_RE = re.compile(r"^(?:[a-ząčęėįšųūž]|[–—-]\s)")
# some old pages break every line of the text into a paragraph of its own: a paragraph that does not end its sentence
# ("... (Baudžiamojo kodekso 62" | "straipsnis); ...") runs on into the next one
SENTENCE_END_RE = re.compile(r"[.;:!?…][\s»“”\"')\]]*$")
# editorial remarks that old pages do not set in italics: the label, then one line for each amending act
NOTE_LABEL_RE = re.compile(r"^(?:Straipsnio|Skyriaus|Skirsnio|Dalies|Punkto|Priedo)(?:\s+(?:dalies|punkto))?\s+pakeitimai:")
PLAIN_ACT_RE = re.compile(r"^(?:\{#\w+\s*;\}\s*)?Nr\.\s*\S")
# old pages print two wordings of a unit one after the other, each under a label of the editors
# ("3 dalies redakcija iki 2014-12-31:", "Straipsnio redakcija nuo 2015-01-01:", "Straipsnis papildomas 5 dalimi nuo 2015-01-01:")
_DAY = r"(?:\d{4}-\d{2}-\d{2}|\d{4}\s*m\.\s*\w+\s+\d+\s*d\.)"
WORDING_LABEL_RE = re.compile(r"^(?!\d+(?:\^\d+)?[.)]\s)[^.;:]{0,80}?(?:\bredakcija\s+(?:nuo|iki)|\bpapildom(?:as|a|i)\b[^.;:]{0,40}?\snuo|\b[Pp]apildyta\s+nuo)\s+"
                              + _DAY + r"\s*:?\s*$")
# the editors mark a unit they comment on with an asterisk ("*2. Tas, kas ...", "*189^1 straipsnis."); the remark itself begins "*Pastaba"
STAR_RE = re.compile(r"^\*+\s*(?=\d)")
REMARK_RE = re.compile(r"^\*?\s*Pastab(?:a|os)\s*[.:]")
# every rule of the reading without a block tree can be switched off, to measure what it does (ltlaw/flatcheck.py)
OPT = {"blocks": True, "headings": True, "caps": True, "placeholders": True, "style": True, "lower": True, "run_on": True,
       "tables": True, "signature": True, "notes": True, "labels": True, "asterisk": True, "remarks": True}


def _blocks(el):
    """Every paragraph under el in order: <p>, and the few <h1>..<h6> and <pre> that hold text of their own."""
    if not OPT["blocks"]:
        yield from el.iter("p")
        return
    for b in el.iter(*BLOCKS):
        if b.tag == "p" or not any(a.tag in BLOCKS for a in b.iterancestors()):
            yield b


def _all_capitals(t):
    letters = re.sub(r"[\W\d_]", "", t)
    return len(letters) >= 4 and letters == letters.upper()


def num_str(main, sup):
    return main + (f"^{sup}" if sup else "")


def num_key(num):
    """'53' -> (53, 0, 0); '5^1' -> (5, 0, 1); '6.228^1' -> (6, 228, 1)"""
    main, _, sup = num.partition("^")
    a, _, b = main.partition(".")
    return (int(a), int(b or 0), int(sup or 0))


def _fix_sups(doc):
    """<sup>1</sup> -> '^1'. A superscript without digits is dropped but counted."""
    dropped = 0
    for s in list(doc.iter("sup")):
        digits = re.sub(r"\D", "", s.text_content())
        if not digits and s.text_content().strip():
            dropped += 1
        rep = (("^" + digits) if digits else "") + (s.tail or "")
        parent, prev = s.getparent(), s.getprevious()
        if prev is not None:
            prev.tail = (prev.tail or "") + rep
        else:
            parent.text = (parent.text or "") + rep
        parent.remove(s)
    return dropped


def _ptext(p):
    t = "".join(p.itertext()).replace("\xa0", " ")
    t = re.sub(r"\s+", " ", t).strip()
    return re.sub(r"\^(\d+)\^(\d+)", r"^\1\2", t)


def _italic_share(p, total):
    if not total:
        return 0.0
    it = sum(len(re.sub(r"\s", "", i.text_content())) for i in p.iter("i") if not any(a.tag == "i" for a in i.iterancestors()))
    return it / total


def _paras(div):
    out = []
    for p in div.xpath(_BLOCK_XP if OPT["blocks"] else "./p"):
        t = _ptext(p)
        if not t:
            continue
        n = len(re.sub(r"\s", "", t))
        out.append({"t": t, "it": _italic_share(p, n), "links": DOCID_RE.findall(" ".join(p.xpath(".//a/@href")))})
    return out


def _split_notes(paras, keep_first=True):
    """Own paragraphs -> (text paragraphs, notes). A note is an all-italic paragraph (editorial remark)."""
    text, notes, plain = [], [], False
    for k, p in enumerate(paras):
        is_note = p["it"] >= 0.9 and not (keep_first and k == 0)
        if not is_note and OPT["notes"] and k and (NOTE_LABEL_RE.match(p["t"]) or (plain and PLAIN_ACT_RE.match(p["t"]))):
            is_note = plain = True  # the remark under an article, not set in italics: the label, then one line an act
        elif not is_note:
            plain = False
        if not is_note:
            text.append(p["t"])
            continue
        m = ACT_LINE_RE.match(p["t"])
        if m and notes:
            notes[-1]["acts"].append({"nr": m.group(1), "date": m.group(2), "doc": (p["links"] or [None])[0]})
        else:
            notes.append({"label": p["t"], "acts": []})
    return text, notes


def parse(html_text, doc_id=""):
    doc = LH.fromstring(html_text)
    dropped_sups = _fix_sups(doc)
    body = doc.body
    roots = [d for d in body.xpath(".//div[starts-with(@id,'part_')]")
             if not d.xpath("ancestor::div[starts-with(@id,'part_')]")]
    law = {"doc_id": doc_id, "units": [], "segments": [], "repealed_sections": [], "containers": [],
           "anomalies": {"dropped_sups": dropped_sups, "orphan_numbered": 0, "nested_article": 0},
           "version_from": None, "version_to": None, "new_wording": None}
    head = " ".join(p["t"] for r in roots[:1] for p in _paras(r))
    m = VERSION_RE.search(head)
    if m:
        law["version_from"], law["version_to"] = m.group(1), m.group(2)
    m = NEW_WORDING_RE.search(head)
    if m:
        law["new_wording"] = m.group(1)
    law["head"] = head[:600]
    units = law["units"]
    state = {"seg": -1, "root": -1, "prev_key": None, "last_art": None}

    def add(kind, **kw):
        u = {"i": len(units), "kind": kind, "seg": state["seg"], "num": None, "art": None, "part": None,
             "point": None, "parent": None, "repealed": None, "implicit": False, "text": "", "heading": "",
             "notes": [], "flat": False}
        u.update(kw)
        units.append(u)
        return u

    def children_from_paragraphs(parent_u, lines):
        """Older pages keep parts and points as plain paragraphs inside the article block."""
        cur_part, n_unnum, last = None, 0, None
        # does the article number its parts? ("3. Neteko galios ..." alone does not say so: editors number such a line themselves)
        numbered = OPT["style"] and any(m and not REPEALED_RE.match(m.group(3)) for m in map(PART_RE.match, lines))

        def goes_on(t):
            if last is None:  # nothing but the heading so far: the heading runs on, or the article has words of its own
                parent_u["text"] += ("\n" if parent_u["text"] else "") + t
            else:
                last["text"] += "\n" + t
            law["anomalies"]["continued_paragraphs"] = law["anomalies"].get("continued_paragraphs", 0) + 1

        for n, t in enumerate(lines):
            mp, mq = PART_RE.match(t), POINT_RE.match(t)
            # ("3. Neteko galios nuo 2024-01-01" ends without a stop, yet nothing runs on from it)
            open_end = (OPT["run_on"] and n > 0 and last is not None and not SENTENCE_END_RE.search(lines[n - 1])
                        and not PLACEHOLDER_RE.match(lines[n - 1]))
            if mp:
                rep = REPEALED_RE.match(mp.group(3))
                cur_part = add("part", num=num_str(mp.group(1), mp.group(2)), art=parent_u["art"], parent=parent_u["i"],
                               text=t, flat=True, repealed=(rep.group(1) or "") if rep else None)
                cur_part["part"] = cur_part["num"]
            elif mq:
                host = cur_part or parent_u
                rep = REPEALED_RE.match(mq.group(3))
                add("point", num=num_str(mq.group(1), mq.group(2)), art=parent_u["art"], part=host.get("part"),
                    point=num_str(mq.group(1), mq.group(2)), parent=host["i"], text=t, flat=True,
                    repealed=(rep.group(1) or "") if rep else None)
            elif numbered or open_end or (OPT["lower"] and LOWER_START_RE.match(t)) or (OPT["remarks"] and REMARK_RE.match(t)):
                # the article numbers its parts, so a paragraph without a number is no part of its own
                goes_on(t)
                continue
            else:
                n_unnum += 1
                cur_part = add("part", num=str(n_unnum), art=parent_u["art"], parent=parent_u["i"], text=t,
                               flat=True, implicit=True)
                cur_part["part"] = cur_part["num"]
            last = units[-1]

    def new_article(ma, root_i, path, text, notes):
        num = num_str(ma.group(1), ma.group(2))
        key = num_key(num)
        # a new numbering sequence (approval law -> code, law -> annexed statute) starts again at article 1
        restart = (state["prev_key"] is not None and key <= state["prev_key"] and key[0] == 1
                   and key[1] in (0, 1) and key[2] == 0)
        if state["seg"] < 0 or restart:
            state["seg"] += 1
            state["root"] = root_i
            law["segments"].append({"idx": state["seg"], "root": root_i, "root_lead": path[0] if path else "", "first": num})
        state["prev_key"] = key
        rep = REPEALED_RE.match(ma.group(3))
        u = add("article", num=num, art=num, heading=ma.group(3)[:300], notes=notes, text="\n".join(text[1:]),
                repealed=(rep.group(1) or "") if rep else None, section=" / ".join(path[1:])[:200])
        state["last_art"] = num
        return u

    def parse_flat():
        """Pages without any block tree (old, 'unofficial text' pages): read the paragraphs in order."""
        ps = []
        for p in _blocks(body):
            if OPT["tables"] and any(a.tag in ("td", "th") for a in p.iterancestors()):
                law["anomalies"]["table_paragraphs_left_out"] = law["anomalies"].get("table_paragraphs_left_out", 0) + 1
                continue  # with a block tree the cells of a table are no unit either
            t = _ptext(p)
            if t and OPT["asterisk"] and STAR_RE.match(t):
                t = STAR_RE.sub("", t)
                law["anomalies"]["asterisk_numbers"] = law["anomalies"].get("asterisk_numbers", 0) + 1
                if ART_RE.match(t):  # the plain count of headings below does not see such a heading
                    law["anomalies"]["asterisk_headings"] = law["anomalies"].get("asterisk_headings", 0) + 1
            if t:
                ps.append({"t": t, "it": _italic_share(p, len(re.sub(r"\s", "", t)))})
        merged = []
        for p in ps:  # a heading broken over two paragraphs: "2" + "straipsnis. ..."
            if merged and re.fullmatch(r"\d+(\^\d+)?", merged[-1]["t"]) and p["t"].startswith("straipsnis"):
                merged[-1] = {"t": merged[-1]["t"] + " " + p["t"], "it": 0.0}
                law["anomalies"]["split_heading_merged"] = law["anomalies"].get("split_heading_merged", 0) + 1
            else:
                merged.append(p)
        cur, buf, in_note = None, [], False
        for p in merged:
            ma = ART_RE.match(p["t"])
            if ma:
                if cur is not None and buf:
                    children_from_paragraphs(cur, buf)
                cur, buf, in_note = new_article(ma, 0, [], [p["t"]], []), [], False
            elif cur is not None:
                t = p["t"]
                if OPT["notes"] and (NOTE_LABEL_RE.match(t) or (in_note and PLAIN_ACT_RE.match(t))):
                    cur["notes"].append({"label": t, "acts": []})  # as with remarks in italics on these pages: one note a line
                    in_note = True
                    law["anomalies"]["plain_notes"] = law["anomalies"].get("plain_notes", 0) + 1
                    continue
                in_note = False
                if OPT["labels"] and len(t) < 160 and WORDING_LABEL_RE.match(t):
                    cur["notes"].append({"label": t, "acts": []})  # both wordings stay in the article; the label is no text of the law
                    law["anomalies"]["wording_labels"] = law["anomalies"].get("wording_labels", 0) + 1
                    continue
                unit_gone = OPT["placeholders"] and (PLACEHOLDER_RE.match(t) or PART_PLACEHOLDER_RE.match(t))
                section_gone = not unit_gone and SECTION_REPEALED_ANY_RE.search(t) and len(t) < 200
                if section_gone:
                    law["repealed_sections"].append({"seg": max(state["seg"], 0), "lead": t[:160], "after": state["last_art"],
                                                     "date": SECTION_REPEALED_ANY_RE.search(t).group(1) or "", "before": None, "root": 0})
                heading = not unit_gone and len(t) < 300 and not PART_RE.match(t) and not POINT_RE.match(t) and (
                    (OPT["headings"] and (SECTION_HEAD_RE.match(t) or section_gone)) or (OPT["caps"] and _all_capitals(t)))
                # the signature is a short line; a part may begin with the same words ("Respublikos Prezidentas ir Vyriausybė ...")
                stop = FLAT_STOP_RE.match(t) and (len(t) < 120 or t.startswith("_") or not OPT["signature"])
                if stop or heading:
                    # the title under a chapter heading, an annex, the signature: nothing of it belongs to the article before
                    children_from_paragraphs(cur, buf)
                    cur, buf = None, []
                    law["anomalies"]["flat_headings"] = law["anomalies"].get("flat_headings", 0) + bool(heading)
                elif p["it"] >= 0.9 and not unit_gone:
                    cur["notes"].append({"label": t, "acts": []})
                else:
                    buf.append(t)
        if cur is not None and buf:
            children_from_paragraphs(cur, buf)

    def walk(div, parent_u, root_i, path):
        paras = _paras(div)
        lead = paras[0]["t"] if paras else ""
        kids = div.xpath("./div[starts-with(@id,'part_')]")
        ma = ART_RE.match(lead)
        if ma:
            if parent_u is not None:
                law["anomalies"]["nested_article"] += 1
            text, notes = _split_notes(paras)
            u = new_article(ma, root_i, path, text, notes)
            if kids:
                n_unnum = 0
                for k in kids:
                    n_unnum = walk_inner(k, u, u, n_unnum)
            elif len(text) > 1:
                u["text"] = ""
                children_from_paragraphs(u, text[1:])
            return
        if parent_u is None:
            ms = SECTION_REPEALED_RE.match(lead)
            # the placeholder may also be an editorial remark under the heading ("VI dalis neteko galios nuo ...")
            ms2 = next((m for m in (SECTION_REPEALED_ANY_RE.search(p["t"]) for p in paras[:6]) if m), None)
            if ms or ms2:
                law["repealed_sections"].append({"seg": max(state["seg"], 0), "lead": lead[:160],
                                                 "date": (ms.group(3) if ms else ms2.group(1)) or "",
                                                 "after": state["last_art"], "before": None, "root": root_i})
            elif not kids and lead:
                law["containers"].append({"root": root_i, "lead": lead[:120], "paras": len(paras)})
                if PART_RE.match(lead) or POINT_RE.match(lead):
                    law["anomalies"]["orphan_numbered"] += 1
            for k in kids:
                walk(k, None, root_i, path + [lead[:80]])

    def walk_inner(div, art_u, parent_u, n_unnum):
        paras = _paras(div)
        if not paras:
            for k in div.xpath("./div[starts-with(@id,'part_')]"):
                n_unnum = walk_inner(k, art_u, parent_u, n_unnum)
            return n_unnum
        lead = paras[0]["t"]
        if ART_RE.match(lead):  # an article wrapped inside another article's block: treat as a sibling
            law["anomalies"]["nested_article"] += 1
            walk(div, None, state["root"], [])
            return n_unnum
        if OPT["notes"] and (NOTE_LABEL_RE.match(lead) or (state.get("note_under") == art_u["i"] and PLAIN_ACT_RE.match(lead))):
            # the remark under an article set as a block of its own ("Straipsnio pakeitimai:", then a block for each act),
            # in italics or not: no part of the article
            art_u["notes"] += _split_notes([dict(q, it=1.0) for q in paras], keep_first=False)[1]
            law["anomalies"]["note_blocks"] = law["anomalies"].get("note_blocks", 0) + 1
            state["note_under"] = art_u["i"]
            for k in div.xpath("./div[starts-with(@id,'part_')]"):  # the register sometimes nests the next unit inside the remark
                n_unnum = walk_inner(k, art_u, parent_u, n_unnum)
            return n_unnum
        state["note_under"] = None
        text, notes = _split_notes(paras)
        mp, mq = PART_RE.match(lead), POINT_RE.match(lead)
        body_txt = "\n".join(text)
        if mq:
            rep = REPEALED_RE.match(mq.group(3))
            num = num_str(mq.group(1), mq.group(2))
            up = parent_u
            while up["kind"] in ("point", "sub") and up["parent"] is not None:
                up = units[up["parent"]]
            if up is not parent_u and parent_u["kind"] == "point":
                # mis-nested page: point 3^2 sits inside the block of point 3^1. A list that starts at 1 inside a point is its own list.
                if num == "1":
                    parent_u["own_list"] = True
                a, b = num_key(parent_u["num"]), num_key(num)
                follows = (a[0] == b[0] and b[2] == a[2] + 1) or (b[0] == a[0] + 1 and b[2] == 0)  # num_key: (number, dotted, superscript)
                taken = any(x["kind"] == "point" and x["parent"] == up["i"] and x["num"] == num for x in units)
                if follows and not taken and not parent_u.get("own_list"):
                    parent_u = up
                    law["anomalies"]["promoted_points"] = law["anomalies"].get("promoted_points", 0) + 1
            u = add("point", num=num, art=art_u["art"], part=parent_u.get("part"),
                    parent=parent_u["i"], text=body_txt, notes=notes, repealed=(rep.group(1) or "") if rep else None)
            u["point"] = u["num"]
        elif mp and parent_u["kind"] == "article":
            rep = REPEALED_RE.match(mp.group(3))
            u = add("part", num=num_str(mp.group(1), mp.group(2)), art=art_u["art"], parent=parent_u["i"],
                    text=body_txt, notes=notes, repealed=(rep.group(1) or "") if rep else None)
            u["part"] = u["num"]
            art_u["last_part"] = u["num"]
            # some pages keep several parts (and their points) as plain paragraphs of ONE block:
            # a paragraph numbered exactly next-in-sequence starts a new part, "n)" starts a point
            own, cur_part = [text[0]], u
            for t in text[1:]:
                m2, q2 = PART_RE.match(t), POINT_RE.match(t)
                if m2 and not m2.group(2) and cur_part["num"].isdigit() and int(m2.group(1)) == int(cur_part["num"]) + 1:
                    rep2 = REPEALED_RE.match(m2.group(3))
                    cur_part = add("part", num=m2.group(1), art=art_u["art"], parent=parent_u["i"], text=t, flat=True,
                                   repealed=(rep2.group(1) or "") if rep2 else None)
                    cur_part["part"] = cur_part["num"]
                    art_u["last_part"] = cur_part["num"]
                    law["anomalies"]["absorbed_units"] = law["anomalies"].get("absorbed_units", 0) + 1
                elif q2:
                    rep2 = REPEALED_RE.match(q2.group(3))
                    add("point", num=num_str(q2.group(1), q2.group(2)), art=art_u["art"], part=cur_part["num"],
                        point=num_str(q2.group(1), q2.group(2)), parent=cur_part["i"], text=t, flat=True,
                        repealed=(rep2.group(1) or "") if rep2 else None)
                    law["anomalies"]["absorbed_units"] = law["anomalies"].get("absorbed_units", 0) + 1
                elif cur_part is u:
                    own.append(t)
                else:
                    cur_part["text"] += "\n" + t
            u["text"] = "\n".join(own)
        elif (mp and parent_u["kind"] == "part" and not mp.group(2) and str(art_u.get("last_part", "")).isdigit()
              and int(mp.group(1)) == int(art_u["last_part"]) + 1):
            # mis-nested page: the next part sits inside the previous part's block; it is still a part of the article
            rep = REPEALED_RE.match(mp.group(3))
            u = add("part", num=mp.group(1), art=art_u["art"], parent=art_u["i"], text=body_txt, notes=notes, flat=True,
                    repealed=(rep.group(1) or "") if rep else None)
            u["part"] = u["num"]
            art_u["last_part"] = u["num"]
            law["anomalies"]["promoted_parts"] = law["anomalies"].get("promoted_parts", 0) + 1
        elif parent_u["kind"] == "article" and OPT["lower"] and LOWER_START_RE.match(lead) and units[-1] is not art_u and units[-1]["art"] == art_u["art"]:
            # a block of its own, but the sentence of the unit before it runs on here ("Tas, kas ..., | baudžiamas ..."): no new part
            prev = units[-1]
            u = add("sub", art=art_u["art"], part=prev.get("part"), point=prev.get("point"), parent=prev["i"], text=body_txt, notes=notes)
            law["anomalies"]["lower_start_joined"] = law["anomalies"].get("lower_start_joined", 0) + 1
        elif parent_u["kind"] == "article":
            n_unnum += 1
            u = add("part", num=str(n_unnum), art=art_u["art"], parent=parent_u["i"], text=body_txt, notes=notes, implicit=True)
            u["part"] = u["num"]
        else:
            u = add("sub", art=art_u["art"], part=parent_u.get("part"), point=parent_u.get("point"),
                    parent=parent_u["i"], text=body_txt, notes=notes)
        inner = 0
        for k in div.xpath("./div[starts-with(@id,'part_')]"):
            inner = walk_inner(k, art_u, u, inner)
        return n_unnum

    for ri, r in enumerate(roots):
        walk(r, None, ri, [])
    law["flat_page"] = not roots
    if not roots:
        parse_flat()
    # a repealed section sits between two articles: remember the one that follows it
    arts = [u for u in units if u["kind"] == "article"]
    for rs in law["repealed_sections"]:
        seq = [a["num"] for a in arts if a["seg"] == rs["seg"]]
        if rs["after"] in seq and seq.index(rs["after"]) + 1 < len(seq):
            rs["before"] = seq[seq.index(rs["after"]) + 1]
    # independent second reading: count article headings among all paragraphs, ignoring the block tree
    flat = []
    for p in _blocks(body):
        t = _ptext(p)
        m2 = ART_RE.match(t) if t else None
        if m2:
            flat.append(num_str(m2.group(1), m2.group(2)))
    tree = [a["num"] for a in arts]
    law["flat_articles"] = len(flat)
    law["structure_ok"] = bool(tree) and (flat == tree or (law["flat_page"] and len(flat) + law["anomalies"].get("split_heading_merged", 0) + law["anomalies"].get("asterisk_headings", 0) == len(tree)))
    return law


def segment_articles(law, seg):
    return [u for u in law["units"] if u["kind"] == "article" and u["seg"] == seg]


def numbering_anomalies(law):
    """Duplicates, order breaks and gaps in article numbers, per segment. Gaps covered by a repealed section are 'explained'."""
    out = []
    for s in law["segments"]:
        arts = segment_articles(law, s["idx"])
        seen = {}
        prev = None
        for a in arts:
            k = num_key(a["num"])
            if a["num"] in seen:
                out.append({"type": "duplicate", "seg": s["idx"], "num": a["num"], "units": [seen[a["num"]], a["i"]]})
            seen[a["num"]] = a["i"]
            if prev is not None and k < num_key(prev):
                out.append({"type": "order", "seg": s["idx"], "num": a["num"], "after": prev})
            if prev is not None and k[1] == 0 and num_key(prev)[1] == 0 and k[0] - num_key(prev)[0] > 1:
                covered = any(rs["seg"] == s["idx"] and rs["after"] == prev for rs in law["repealed_sections"])
                out.append({"type": "gap", "seg": s["idx"], "after": prev, "before": a["num"],
                            "missing": [str(x) for x in range(num_key(prev)[0] + 1, k[0])], "explained": covered})
            prev = a["num"]
    return out
