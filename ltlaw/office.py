"""An edition that e-tar.lt offers only as a file is turned into the plain page the parser reads.

A few editions have no page of their own: the register offers them as DOCX (with ODT and PDF) or as an old
binary DOC only. DOCX is read here as data (a zip of XML parts; it is never opened in an office program);
DOC is read by the program antiword (it comes with Git for Windows; elsewhere it is a package of that name).
The result is a page without the block tree, so the parser's flat reading applies: paragraphs in order,
<i> for italics, <sup> for superscripts, tables as tables, links kept. What cannot be carried over is counted
in the notes; a conversion with a count listed in BLOCKING is "not complete" and is never stored as a page.

The file itself is kept in the page store beside the page made from it; both hashes are in
<data_dir>/editions/<law>/converted.json.

usage: python -I run.py office repair <data_dir>          laws stored with the adopted text although an edition is in force: fetch again
       python -I run.py office validate <data_dir> <n>    dev editions that have a page and a file: convert the file, compare with the page
       python -I run.py office crosscheck <data_dir>      every converted edition against the ODT of the same edition and the adopted text
"""
import collections
import csv
import difflib
import hashlib
import html
import io
import itertools
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile

from lxml import etree
from lxml import html as LH

from . import fetch as F
from . import store
from .fetch import BASE, fname

VERSION = "office.py 1"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
ODT = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
PREFER = ("MSO2010_DOCX", "MSO2003_DOC")  # formats read, best first
EXT = {"MSO2010_DOCX": ".docx", "MSO2003_DOC": ".doc", "OO3_ODT": ".odt"}
# any of these in the notes means text or numbering would be lost or misplaced: such a file is refused, not guessed at
BLOCKING = ("auto_numbered", "tracked_changes", "text_boxes", "note_references", "symbols", "text_not_carried",
            "lists", "unaligned_paragraphs", "lines_only_in_text_reading")
MAX_PART = 200 * 2**20  # bytes of one unpacked part; a file claiming more is not a legal text
MAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")


def _xml(raw):
    return etree.fromstring(raw, etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False, recover=False))


def _part(z, name):
    if z.getinfo(name).file_size > MAX_PART:
        raise ValueError(f"part {name} is too large to be a text")
    return z.read(name)


def _chars(s):
    return len(re.sub(r"\s", "", s))


def _on(el):
    """<w:i/> and <w:i w:val="true"/> switch on, "0"/"false"/"off" switch off; None: not said here"""
    return None if el is None else el.get(W + "val", "true") not in ("0", "false", "off")


def _serialize(segs):
    out = []
    for (it, va, link), grp in itertools.groupby(segs, key=lambda s: s[1:]):
        t = html.escape("".join(s[0] for s in grp), quote=False)
        if va == "superscript":
            t = f"<sup>{t}</sup>"
        elif va == "subscript":
            t = f"<sub>{t}</sub>"
        if it:
            t = f"<i>{t}</i>"
        if link:
            t = f'<a href="{html.escape(link)}">{t}</a>'
        out.append(t)
    return "".join(out) or "&nbsp;"


def _page(blocks, source):
    return ('<html>\n<head>\n<meta http-equiv="Content-Type" content="text/html; charset=utf-8">\n'
            f'<meta name="Generator" content="ltlaw {VERSION}, from {source}">\n</head>\n<body>\n<div class="WordSection1">\n'
            + "\n".join(blocks) + "\n</div>\n</body>\n</html>\n").encode("utf-8")


class _Docx:
    def __init__(self, raw):
        z = zipfile.ZipFile(io.BytesIO(raw))
        names = set(z.namelist())
        main = "word/document.xml"
        if main not in names:
            rels = _xml(_part(z, "_rels/.rels"))
            main = next(r.get("Target").lstrip("/") for r in rels if r.get("Type", "").endswith("/officeDocument"))
        folder, base = os.path.split(main)
        self.notes = collections.Counter()
        self.fields = []  # complex fields now open: {"instr": text, "result": the result part has begun}
        self.rels = {}
        rp = f"{folder}/_rels/{base}.rels"
        if rp in names:
            self.rels = {r.get("Id"): r.get("Target") for r in _xml(_part(z, rp)) if r.get("TargetMode") == "External"}
        self.styles, self.default_p, self.doc_default = {}, None, (None, None, None)
        sp = f"{folder}/styles.xml"
        if sp in names:
            root = _xml(_part(z, sp))
            dd = root.find(f"{W}docDefaults/{W}rPrDefault/{W}rPr")
            self.doc_default = self._rpr(dd)
            for s in root.iter(W + "style"):
                based, ppr = s.find(W + "basedOn"), s.find(W + "pPr")
                num = ppr.find(W + "numPr") if ppr is not None else None
                self.styles[s.get(W + "styleId")] = (based.get(W + "val") if based is not None else None,
                                                     self._rpr(s.find(W + "rPr")), self._numbered(num))
                if s.get(W + "type") == "paragraph" and s.get(W + "default") in ("1", "true"):
                    self.default_p = s.get(W + "styleId")
        self.body = _xml(_part(z, main)).find(W + "body")
        if self.body is None:
            raise ValueError("no text body in the file")

    @staticmethod
    def _rpr(rpr):
        if rpr is None:
            return (None, None, None)
        va = rpr.find(W + "vertAlign")
        return (_on(rpr.find(W + "i")), va.get(W + "val") if va is not None else None, _on(rpr.find(W + "vanish")))

    @staticmethod
    def _numbered(num):
        if num is None:
            return None
        nid = num.find(W + "numId")
        return nid is None or nid.get(W + "val") != "0"

    def _chain(self, sid):
        seen = set()
        while sid in self.styles and sid not in seen:
            seen.add(sid)
            yield self.styles[sid]
            sid = self.styles[sid][0]

    def _props(self, rpr, pstyle):
        """italic, vertical position, hidden: the run itself, its character style, the paragraph style, the defaults"""
        direct = self._rpr(rpr)
        rs = rpr.find(W + "rStyle") if rpr is not None else None
        layers = [direct] + [s[1] for s in self._chain(rs.get(W + "val") if rs is not None else None)]
        layers += [s[1] for s in self._chain(pstyle or self.default_p)] + [self.doc_default]
        return tuple(next((x[k] for x in layers if x[k] is not None), None) for k in range(3))

    def _boxes(self, el):
        """Text boxes under a drawing. A drawing is often stored twice (new form and fallback): one of them is read."""
        if el.tag == MC + "AlternateContent":
            branches = [b for b in el if b.tag in (MC + "Choice", MC + "Fallback")]
            use = next((b for b in branches if b.find(f".//{W}txbxContent") is not None), None)
            for b in branches:
                if b is not use:
                    self.notes["chars_in_duplicate_branch"] += sum(_chars(t.text or "") for t in b.iter(W + "t"))
            return [] if use is None else self._boxes_in(use)
        return self._boxes_in(el)

    def _boxes_in(self, el):
        out = []
        for tb in el.iter(W + "txbxContent"):
            a = tb.getparent()
            while a is not None and a is not el and a.tag != W + "txbxContent":
                a = a.getparent()
            if a is None or a is el:  # not inside another text box
                out.append(tb)
        return out

    def _run(self, r, pstyle, href, segs, boxes):
        it, va, hidden = self._props(r.find(W + "rPr"), pstyle)
        for c in r:
            t = c.tag
            if t == W + "fldChar":
                k = c.get(W + "fldCharType")
                if k == "begin":
                    self.fields.append({"instr": "", "result": False})
                elif k == "separate" and self.fields:
                    self.fields[-1]["result"] = True
                elif k == "end" and self.fields:
                    self.fields.pop()
                continue
            if t == W + "instrText":
                if self.fields:
                    self.fields[-1]["instr"] += c.text or ""
                continue
            text = None
            if t == W + "t":
                text = c.text or ""
            elif t == W + "tab":
                text = " "
            elif t == W + "cr":  # the register's own pages start a new paragraph here (old editions hold one line per <w:cr/>)
                segs.append((None, False, None, None))
                self.notes["line_ends_as_paragraphs"] += 1
            elif t == W + "br":  # ... and keep this one inside the paragraph, as <br>
                text = "" if c.get(W + "type") in ("page", "column") else " "
            elif t == W + "noBreakHyphen":
                text = "-"
                self.notes["no_break_hyphens"] += 1
            elif t == W + "softHyphen":  # the pages carry it as U+00AD; the same character here, so both routes read the same text
                text = "\u00ad"
                self.notes["soft_hyphens"] += 1
            elif t == W + "sym":
                self.notes["symbols"] += 1
            elif t in (W + "footnoteReference", W + "endnoteReference"):
                self.notes["note_references"] += 1
            elif t in (W + "drawing", W + "pict", W + "object", MC + "AlternateContent"):
                self.notes["pictures"] += 1
                boxes += self._boxes(c)
            if not text:
                continue
            if any(not f["result"] for f in self.fields):  # between "begin" and "separate" a field holds its instruction, not text
                self.notes["chars_in_field_code"] += _chars(text) if t == W + "t" else 0
                continue
            if hidden:
                self.notes["hidden_runs"] += 1
                self.notes["chars_hidden"] += _chars(text) if t == W + "t" else 0
                continue
            link = href
            for f in self.fields:
                m = re.match(r'\s*HYPERLINK\s+"?([^"\s]+)', f["instr"])
                link = link or (m.group(1) if m else None)
            if t == W + "t":
                self.notes["chars_carried"] += _chars(text)
            segs.append((text, bool(it), va, link))

    def _inline(self, el, pstyle, href, segs, boxes):
        for c in el:
            t = c.tag
            if t == W + "r":
                self._run(c, pstyle, href, segs, boxes)
            elif t == W + "hyperlink":
                self._inline(c, pstyle, self.rels.get(c.get(REL + "id")) or href, segs, boxes)
            elif t == W + "fldSimple":
                m = re.match(r'\s*HYPERLINK\s+"?([^"\s]+)', c.get(W + "instr", ""))
                self._inline(c, pstyle, (m.group(1) if m else None) or href, segs, boxes)
            elif t in (W + "del", W + "moveFrom"):
                self.notes["tracked_changes"] += 1
                self.notes["chars_deleted"] += sum(_chars(x.text or "") for x in c.iter(W + "t"))
            elif t in (W + "ins", W + "moveTo"):
                self.notes["tracked_changes"] += 1
                self._inline(c, pstyle, href, segs, boxes)
            elif t in (W + "smartTag", W + "customXml", W + "bdo", W + "dir"):
                self._inline(c, pstyle, href, segs, boxes)
            elif t == W + "sdt":
                sc = c.find(W + "sdtContent")
                if sc is not None:
                    self._inline(sc, pstyle, href, segs, boxes)

    def _p(self, p):
        ppr = p.find(W + "pPr")
        ps = ppr.find(W + "pStyle") if ppr is not None else None
        pstyle = ps.get(W + "val") if ps is not None else None
        numbered = self._numbered(ppr.find(W + "numPr")) if ppr is not None else None
        if numbered is None:
            numbered = next((s[2] for s in self._chain(pstyle or self.default_p) if s[2] is not None), False)
        every, boxes, out = [], [], []
        self._inline(p, pstyle, None, every, boxes)
        self.notes["auto_numbered"] += bool(numbered) and bool("".join(s[0] or "" for s in every).strip())  # the number is drawn by the program, it is not in the text
        for is_end, grp in itertools.groupby(every, key=lambda s: s[0] is None):
            segs = list(grp)
            if is_end:
                continue
            if "".join(s[0] for s in segs).strip():
                self.notes["paragraphs"] += 1
                self.notes["italic_paragraphs"] += all(s[1] for s in segs if s[0].strip())
                self.notes["superscripts"] += sum(1 for s in segs if s[2] == "superscript")
            out.append('<p class="MsoNormal">' + _serialize(segs) + "</p>")
        out = out or ['<p class="MsoNormal">&nbsp;</p>']
        for b in boxes:
            self.notes["text_boxes"] += 1
            out += self._blocks(b)
        return "\n".join(out)

    def _blocks(self, parent):
        out = []
        for el in parent:
            t = el.tag
            if t == W + "p":
                out.append(self._p(el))
            elif t == W + "tbl":
                self.notes["tables"] += 1
                rows = []
                for tr in el.iterchildren(W + "tr"):
                    rows.append("<tr>" + "".join("<td>" + "\n".join(self._blocks(tc)) + "</td>" for tc in tr.iterchildren(W + "tc")) + "</tr>")
                out.append("<table>\n" + "\n".join(rows) + "\n</table>")
            elif t == W + "sdt":
                sc = el.find(W + "sdtContent")
                if sc is not None:
                    out += self._blocks(sc)
            elif t in (W + "customXml", W + "smartTag", W + "ins", W + "moveTo"):
                self.notes["tracked_changes"] += t in (W + "ins", W + "moveTo")
                out += self._blocks(el)
            elif t in (W + "del", W + "moveFrom"):
                self.notes["tracked_changes"] += 1
                self.notes["chars_deleted"] += sum(_chars(x.text or "") for x in el.iter(W + "t"))
        return out

    def page(self):
        blocks = self._blocks(self.body)
        n = self.notes
        seen = sum(_chars(t.text or "") for t in self.body.iter(W + "t"))
        accounted = n["chars_carried"] + n["chars_hidden"] + n["chars_deleted"] + n["chars_in_duplicate_branch"] + n["chars_in_field_code"]
        n["text_not_carried"] = seen - accounted  # every character of the file is on the page or counted as left out on purpose
        return _page(blocks, "MSO2010_DOCX"), {k: v for k, v in sorted(n.items()) if v or k in ("paragraphs", "text_not_carried")}


def docx_page(raw):
    return _Docx(raw).page()


# ---------------------------------------------------------------------------------------------- DOC (antiword)

def antiword():
    exe = os.environ.get("LTLAW_ANTIWORD") or shutil.which("antiword")
    if not exe:
        git = shutil.which("git")
        cands = [os.path.join(os.path.dirname(os.path.dirname(git)), "mingw64", "bin", "antiword.exe")] if git else []
        exe = next((c for c in cands + [r"C:\Program Files\Git\mingw64\bin\antiword.exe"] if os.path.exists(c)), None)
    if not exe:
        raise RuntimeError("antiword not found (it comes with Git for Windows; its path can be given in LTLAW_ANTIWORD)")
    return exe


def _antiword(raw):
    """Two readings by antiword: DocBook XML (text as typed, with italics) and plain text, one paragraph per line."""
    exe = antiword()
    env = dict(os.environ)
    share = os.path.join(os.path.dirname(os.path.dirname(exe)), "share", "antiword")
    if os.path.isdir(share):
        env.setdefault("ANTIWORDHOME", share)
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "edition.doc")
        with open(p, "wb") as f:
            f.write(raw)
        out = []
        for args in (["-x", "db"], ["-w", "0", "-m", "UTF-8.txt"]):
            r = subprocess.run([exe] + args + [p], capture_output=True, timeout=300, env=env, cwd=d)
            if r.returncode != 0 or not r.stdout.strip():
                raise ValueError(f"antiword could not read the file: {r.stderr.decode('utf-8', 'replace')[:200]}")
            out.append(r.stdout)
        ver = subprocess.run([exe], capture_output=True, timeout=60, env=env, cwd=d)
        m = re.search(r"Version:\s*(\S+)", (ver.stdout + ver.stderr).decode("utf-8", "replace"))
    return out[0], out[1].decode("utf-8", "replace"), (m.group(1) if m else "?")


def _fold(s):
    return re.sub(r"\s", "", s).casefold()


def doc_page_from(docbook, text, source="MSO2003_DOC"):
    """The DocBook reading gives the text and its italics; it drops the line breaks inside a paragraph and glues the words
    around them. The plain reading has those breaks as line ends, so every paragraph is matched against its lines and a
    space is put back where a line ended. A paragraph that does not match its lines is counted (and the file refused)."""
    notes = collections.Counter()
    root = etree.fromstring(docbook, etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False, recover=True))
    lines = [x for x in (_fold(ln) for ln in text.split("\n")) if x]
    j = [0]

    def segs_of(el):
        segs = []

        def walk(e, it, va):
            if e.text:
                segs.append((e.text, it, va, None))
            for c in e:
                tag = c.tag if isinstance(c.tag, str) else ""
                if tag == "emphasis":
                    walk(c, it or c.get("role") in (None, "italic"), va)
                elif tag in ("superscript", "subscript"):
                    walk(c, it, tag)
                elif tag in ("para", "title", "informaltable", "itemizedlist", "orderedlist"):
                    pass  # a block inside a block is handled by the caller
                else:
                    walk(c, it, va)
                if c.tail:
                    segs.append((c.tail, it, va, None))
        walk(el, False, None)
        return [(re.sub(r"\s+", " ", t), i, v, h) for t, i, v, h in segs]

    def align(segs):
        """Put a space back at every place where the plain reading ends a line inside this paragraph."""
        want = _fold("".join(s[0] for s in segs))
        if not want:
            return segs
        k, acc, cuts = j[0], "", []
        for skip in range(0, 4):  # the plain reading may hold a line the XML reading has not (counted below)
            if k + skip < len(lines) and want.startswith(lines[k + skip]):
                notes["lines_only_in_text_reading"] += skip
                k += skip
                break
        while k < len(lines) and acc != want and want.startswith(acc + lines[k]):
            acc += lines[k]
            k += 1
            if acc != want:
                cuts.append(len(acc))
        if acc != want:
            notes["unaligned_paragraphs"] += 1
            return segs
        j[0] = k
        if not cuts:
            return segs
        notes["line_breaks_restored"] += len(cuts)
        out, pos = [], 0  # pos: folded characters before the current one
        for t, i, v, h in segs:
            buf = ""
            for ch in t:
                n = len(_fold(ch))
                if n and pos in cuts and not buf.endswith(" "):
                    buf += " "
                    cuts.remove(pos)
                buf += ch
                pos += n
            out.append((buf, i, v, h))
        return out

    def para(el, in_table):
        segs = segs_of(el)
        if not in_table:
            segs = align(segs)
        elif _fold("".join(s[0] for s in segs)):
            notes["table_cells_not_matched_to_lines"] += 1
        if "".join(s[0] for s in segs).strip():
            notes["paragraphs"] += 1
            notes["italic_paragraphs"] += all(s[1] for s in segs if s[0].strip())
            notes["superscripts"] += sum(1 for s in segs if s[2] == "superscript")
        return '<p class="MsoNormal">' + _serialize([(t, i, v, h) for t, i, v, h in segs]) + "</p>"

    def blocks(el, in_table):
        out = []
        for c in el:
            tag = c.tag if isinstance(c.tag, str) else ""
            if tag in ("bookinfo", "colspec"):
                continue
            if tag in ("para", "title"):
                out.append(para(c, in_table))
                out += blocks(c, in_table)
            elif tag == "informaltable":
                notes["tables"] += 1
                rows = []
                for row in c.iter("row"):
                    rows.append("<tr>" + "".join("<td>" + para(e, True) + "\n".join(blocks(e, True)) + "</td>" for e in row.iterchildren("entry")) + "</tr>")
                out.append("<table>\n" + "\n".join(rows) + "\n</table>")
            elif tag in ("itemizedlist", "orderedlist"):
                notes["lists"] += 1  # the numbers of a list are drawn by the program, they are not in the text
                out += blocks(c, in_table)
            else:
                out += blocks(c, in_table)
        return out

    body = blocks(root, False)
    if not notes["tables"]:
        notes["lines_only_in_text_reading"] += len(lines) - j[0]
    return _page(body, source), {k: v for k, v in sorted(notes.items()) if v or k == "paragraphs"}


def doc_page(raw):
    docbook, text, ver = _antiword(raw)
    page, notes = doc_page_from(docbook, text)
    notes["antiword"] = ver
    return page, notes


def convert(raw, fmt):
    if fmt == "MSO2010_DOCX":
        return docx_page(raw)
    if fmt == "MSO2003_DOC":
        return doc_page(raw)
    raise ValueError(f"format {fmt} is not read")


def blocking(notes):
    return {k: v for k, v in notes.items() if k in BLOCKING and v}


# ---------------------------------------------------------------------------------------------- the register

def offered(doc, eid=None, page=None):
    """What the portal page of an edition (or of the text in force, eid None) offers:
    (edition id, {format: url}, the page shows the text itself)"""
    if page is None:
        page = F._get(f"{BASE}/portal/lt/legalAct/{doc}/{eid or 'asr'}").decode("utf-8", "replace")
    found = re.findall(r'href="(/rs/actualedition/' + re.escape(doc) + r'/([A-Za-z0-9_]+)/format/([A-Za-z0-9_]+)/)"', page)
    eid = eid or (found[0][1] if found else None)
    frame = re.search(r'<iframe id="legalActFrame" src="/rs/actualedition/', page) is not None
    return eid, {fmt: BASE + url for url, e, fmt in found if e == eid}, frame


def edition_from_file(doc, eid, data_dir, files=None):
    """Store the page of an edition that the register offers only as a file; returns its record in converted.json."""
    d = fname(doc)
    side = os.path.join(data_dir, "editions", d, "converted.json")
    hp = store.page(data_dir, "editions", d, eid + ".html")
    rec = (store.read_json(side) or {}).get(eid)
    if rec and store.has(hp):
        return rec
    if os.environ.get("LTLAW_OFFLINE"):
        raise FileNotFoundError(hp)
    if files is None:
        _, files, frame = offered(doc, eid)
        if frame:  # the page exists after all: its absence a moment ago was the server's trouble, not a missing page
            raise ValueError(f"edition {doc}/{eid}: the register shows a page for it, the file is not used instead")
    fmt = next((f for f in PREFER if f in files), None)
    if not fmt:
        raise ValueError(f"edition {doc}/{eid}: no page and no file in a format that is read (offered: {sorted(files)})")
    raw = F._get(files[fmt])
    page, notes = convert(raw, fmt)
    if blocking(notes):
        raise ValueError(f"edition {doc}/{eid}: the {fmt} file cannot be carried over completely: {blocking(notes)}")
    os.makedirs(os.path.dirname(side), exist_ok=True)
    store.save(store.page(data_dir, "editions", d, eid + EXT[fmt]), raw)
    recs = store.read_json(side) or {}
    recs[eid] = {"format": fmt, "url": files[fmt], "file": eid + EXT[fmt], "source_sha256": hashlib.sha256(raw).hexdigest(),
                 "source_bytes": len(raw), "page_sha256": hashlib.sha256(page).hexdigest(), "converter": VERSION, "notes": notes,
                 "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%S")}
    store.write_json(side, recs, ensure_ascii=False, indent=1, sort_keys=True)
    store.note_sha(data_dir, d, eid, page)
    store.save(hp, page)  # the page gets its name last: until then the edition counts as not downloaded
    return recs[eid]


def converted(data_dir):
    """Every edition stored from a file: (law folder, edition id, record)."""
    base = os.path.join(data_dir, "editions")
    for d in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        for eid, rec in sorted((store.read_json(os.path.join(base, d, "converted.json")) or {}).items()):
            yield d, eid, rec


# ---------------------------------------------------------------------------------------------- checks of the conversion

def paragraphs(page_text, tags=("p",)):
    """Non-empty paragraphs of a page as the parser sees them: (text, mostly italic).
    The parser reads <p> only; a comparison of two renderings passes every tag that holds text."""
    from .parse import _fix_sups, _italic_share, _ptext
    doc = LH.fromstring(page_text)
    _fix_sups(doc)
    out = []
    for p in doc.body.iter(*tags):
        t = _ptext(p)
        if t:
            out.append((t, _italic_share(p, _chars(t)) >= 0.9))
    return out


def odt_paragraphs(raw):
    """An independent reading of the same edition from its ODT file: non-empty paragraphs, text only."""
    z = zipfile.ZipFile(io.BytesIO(raw))
    root = _xml(_part(z, "content.xml"))
    out = []

    def text_of(e):
        t = e.text or ""
        for c in e:
            tag = c.tag if isinstance(c.tag, str) else ""
            if tag == ODT + "s":
                t += " " * int(c.get(ODT + "c", "1"))
            elif tag in (ODT + "tab", ODT + "line-break"):
                t += " "
            elif tag in (ODT + "span", ODT + "a"):
                t += text_of(c)
            t += c.tail or ""
        return t

    for p in root.iter(ODT + "p", ODT + "h"):
        if any(a.tag == ODT + "tracked-changes" for a in p.iterancestors()):
            continue
        t = re.sub(r"\s+", " ", text_of(p).replace("\xa0", " ")).strip()
        if t:
            out.append(t)
    return out


def compare(a, b):
    """Two readings as lists of paragraph texts: how much of each is in the other, ignoring spacing."""
    fa, fb = [re.sub(r"\s", "", x) for x in a], [re.sub(r"\s", "", x) for x in b]
    sm = difflib.SequenceMatcher(None, fa, fb, autojunk=False)
    same = sum(m.size for m in sm.get_matching_blocks())
    ta, tb = "".join(fa), "".join(fb)
    diffs = [(op, a[i1:i2][:2], b[j1:j2][:2]) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
    return {"paragraphs_a": len(a), "paragraphs_b": len(b), "paragraphs_same": same, "chars_a": len(ta), "chars_b": len(tb),
            "whole_text_same": ta == tb,  # the excerpts go into a report: a person's e-mail address in the text is not copied there
            "first_differences": [[op, [MAIL_RE.sub("[el. paštas]", x[:160]) for x in xa], [MAIL_RE.sub("[el. paštas]", x[:160]) for x in xb]] for op, xa, xb in diffs[:6]],
            "differences": len(diffs)}


def validate(data_dir, n):
    """Dev editions that have a page: fetch the file of the same edition, convert it, compare with the page."""
    n = int(n)
    rows = [r for r in csv.DictReader(open(f"{data_dir}/corpus.csv", encoding="utf-8", newline="")) if r["split"] == "dev"]
    pool, from_file = [], {(d, eid) for d, eid, _ in converted(data_dir)}
    for r in rows:
        d = fname(r["doc_id"])
        for e in store.read_json(f"{data_dir}/editions/{d}/index.json") or []:
            p = store.page(data_dir, "editions", d, e["id"] + ".html")
            if os.path.exists(p + ".gz") and os.path.getsize(p + ".gz") < 60_000 and (d, e["id"]) not in from_file:
                pool.append((r["doc_id"], e["id"]))
    rnd = random.Random(20261213)
    old = [x for x in pool if x[1].startswith("TAIS_")]
    new = [x for x in pool if not x[1].startswith("TAIS_")]
    picked = rnd.sample(new, min(n, len(new))) + rnd.sample(old, min(n, len(old)))
    out, keep = [], os.path.join(store.root(data_dir), "office_validation")
    os.makedirs(keep, exist_ok=True)
    before = {(r["doc"], r["edition"]): r for r in store.read_json(f"{data_dir}/office_validation.json") or []}
    for doc, eid in picked:
        rec = {"doc": doc, "edition": eid}
        try:
            old_rec = before.get((doc, eid), {})
            fmt = old_rec.get("format")
            fp = os.path.join(keep, f"{fname(doc)}_{eid}{EXT.get(fmt, '')}")
            if fmt and store.has(fp):  # asked for in an earlier run: the server is not asked again
                rec.update({k: old_rec[k] for k in ("format", "offered", "page_shown")})
            else:
                _, files, frame = offered(doc, eid)
                fmt = next((f for f in PREFER if f in files), None)
                rec.update({"format": fmt, "offered": sorted(files), "page_shown": frame})
                fp = os.path.join(keep, f"{fname(doc)}_{eid}{EXT.get(fmt, '')}")
                if fmt:
                    store.save(fp, F._get(files[fmt]))
            if fmt:
                raw = store.read(fp)
                page, notes = convert(raw, fmt)
                blocks = ("p", "h1", "h2", "h3", "h4", "h5", "h6", "pre", "li")
                a = paragraphs(store.text(store.page(data_dir, "editions", fname(doc), eid + ".html"), "replace"), blocks)
                b = paragraphs(page.decode("utf-8"))
                rec["page_text_outside_p"] = len(a) - len(paragraphs(store.text(store.page(data_dir, "editions", fname(doc), eid + ".html"), "replace")))
                rec.update({"source_sha256": hashlib.sha256(raw).hexdigest(), "notes": notes, "blocking": blocking(notes),
                            "text": compare([x[0] for x in a], [x[0] for x in b])})
                ia, ib = {re.sub(r"\s", "", t) for t, it in a if it}, {re.sub(r"\s", "", t) for t, it in b if it}
                rec["italic_paragraphs"] = {"page": len(ia), "file": len(ib), "both": len(ia & ib)}
        except Exception as e:  # noqa: BLE001 - every failure is in the report
            rec["error"] = f"{type(e).__name__}: {str(e)[:200]}"
        out.append(rec)
        x = rec.get("text") or {}
        print(doc, eid, rec.get("format"), rec.get("error") or rec.get("blocking") or "",
              "paragraphs same/page/file:", x.get("paragraphs_same"), x.get("paragraphs_a"), x.get("paragraphs_b"), "whole text same:", x.get("whole_text_same"))
    store.write_json(f"{data_dir}/office_validation.json", out, ensure_ascii=False, indent=1)


def crosscheck(data_dir):
    """Every converted edition against (1) the ODT of the same edition, read by other code, (2) the adopted text of the law."""
    out = []
    ids = {fname(r["doc_id"]): r["doc_id"] for r in csv.DictReader(open(f"{data_dir}/corpus.csv", encoding="utf-8", newline=""))}
    for d, eid, rec in converted(data_dir):
        doc = ids.get(d, d)
        b = [t for t, _ in paragraphs(store.text(store.page(data_dir, "editions", d, eid + ".html")))]
        r = {"doc": doc, "edition": eid, "format": rec["format"], "paragraphs": len(b)}
        try:
            _, files, _ = offered(doc, eid)
            if "OO3_ODT" in files:
                fp = store.page(data_dir, "editions", d, eid + ".odt")
                if not store.has(fp):
                    store.save(fp, F._get(files["OO3_ODT"]))
                r["odt_sha256"] = hashlib.sha256(store.read(fp)).hexdigest()
                r["against_odt"] = compare(odt_paragraphs(store.read(fp)), b)
            ap = store.page(data_dir, "acts", d + ".html")
            if not store.has(ap):
                raw = F._get(f"{BASE}/rs/legalact/{doc}/")
                store.save(ap, raw)
                store.write_json(f"{data_dir}/acts/{d}.json", {"doc": doc, "sha256": hashlib.sha256(raw).hexdigest(), "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%S")})
            adopted = [t for t, _ in paragraphs(store.text(ap, "replace"))]
            have = {re.sub(r"\s", "", t) for t in b}
            hit = [t for t in adopted if re.sub(r"\s", "", t) in have]
            r["adopted_text"] = {"paragraphs": len(adopted), "found_word_for_word_in_the_edition": len(hit),
                                 "chars": sum(_chars(t) for t in adopted), "chars_found": sum(_chars(t) for t in hit)}
        except Exception as e:  # noqa: BLE001
            r["error"] = f"{type(e).__name__}: {str(e)[:200]}"
        out.append(r)
        print(doc, eid, {k: v for k, v in r.items() if k not in ("doc", "edition")})
    store.write_json(f"{data_dir}/office_crosscheck.json", out, ensure_ascii=False, indent=1)


def stale(data_dir):
    """Laws whose stored text is the adopted one although a consolidated edition was in force when it was fetched."""
    out = []
    for r in csv.DictReader(open(f"{data_dir}/corpus.csv", encoding="utf-8", newline="")):
        meta = store.read_json(f"{data_dir}/raw/{fname(r['doc_id'])}.json") or {}
        eds = store.read_json(f"{data_dir}/editions/{fname(r['doc_id'])}/index.json") or []
        if meta.get("kind") == "original" and any(e["from"] <= meta.get("fetched_at", "")[:10] for e in eds):
            out.append(r["doc_id"])
    return out


def repair(data_dir):
    for doc in stale(data_dir):
        try:
            _, meta = F.fetch_law(doc, data_dir, refresh=True)
            print(doc, meta["kind"], meta.get("converted_from", "page"), meta["edition_url"])
        except Exception as e:  # noqa: BLE001
            print(doc, "FAILED", type(e).__name__, str(e)[:200])
    left = stale(data_dir)
    print("laws still stored with the adopted text although an edition is in force:", len(left), left)
    return not left


if __name__ == "__main__":
    ok = {"repair": repair, "validate": validate, "crosscheck": crosscheck}[sys.argv[1]](*sys.argv[2:])
    sys.exit(0 if ok is not False else 1)
