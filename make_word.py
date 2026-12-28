"""Hace los Word del artículo y de su anexo, en los dos idiomas, a partir de los .md.

    python3 make_word.py      # necesita pandoc y python-docx

El texto se cambia en los .md; los Word no se editan a mano, porque se rehacen enteros.
"""
import datetime
import os
import re
import subprocess
import tempfile

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
PAIRS = ("ARTICULO", "es"), ("ANEXO", "es"), ("ARTICLE", "en"), ("SUPPLEMENT", "en")
GRAY, BLUE = RGBColor(0x55, 0x55, 0x55), RGBColor(0x1F, 0x3A, 0x5F)


def element_(name_, **attributes):
    e = OxmlElement(name_)
    for k, v in attributes.items():
        e.set(qn("w:" + k), str(v))
    return e


def font_(style, size_, bold_=None, color=None, italic_=None, before=0, after=6, name_="Calibri", line=None):
    style.font.name, style.font.size = name_, Pt(size_)
    rf = style.element.get_or_add_rPr().get_or_add_rFonts()
    for a in list(rf.attrib):
        if a.endswith("Theme"):
            del rf.attrib[a]
    for a in ("ascii", "hAnsi", "cs", "eastAsia"):
        rf.set(qn("w:" + a), name_)
    if bold_ is not None:
        style.font.bold = bold_
    if italic_ is not None:
        style.font.italic = italic_
    if color is not None:
        style.font.color.rgb = color
    if hasattr(style, "paragraph_format"):
        f = style.paragraph_format
        f.space_before, f.space_after = Pt(before), Pt(after)
        if line:
            f.line_spacing = line


def sort(d):
    """Pandoc deja algunas marcas fuera del orden que pide el formato de Word; aquí se ponen en su lugar."""
    def first(parent, *names):
        for n in reversed(names):
            for x in parent.findall(qn("w:" + n)):
                parent.remove(x)
                parent.insert(0, x)
    fit_settings = d.settings.element
    first(fit_settings, "writeProtection", "view", "zoom")
    for p in d.element.iter(qn("w:pPr")):
        first(p, "pStyle", "keepNext", "keepLines", "pageBreakBefore")
    for x in d.styles.element.iter(qn("w:style")):
        for n in ("pPr", "rPr", "tblPr", "trPr", "tcPr", "tblStylePr"):
            for y in x.findall(qn("w:" + n)):
                x.remove(y)
                x.append(y)
        for y in x.iter(qn("w:rPr"), qn("w:pPr")):
            y.text = None
    for x in d.part.numbering_part.element.iter(qn("w:nsid")):
        x.set(qn("w:val"), x.get(qn("w:val")).zfill(8))


def repair(d, tongue, title_):
    e = {s.name[:1].upper() + s.name[1:]: s for s in d.styles}
    names = set(e)
    for n in ("Normal", "Body Text", "First Paragraph"):
        if n in names:
            font_(e[n], 11, after=7, line=1.12)
    if "Compact" in names:
        font_(e["Compact"], 11, after=3, line=1.08)
    for n, t, a, b in (("Heading 1", 20, 0, 10), ("Heading 2", 15, 18, 6), ("Heading 3", 12.5, 12, 4)):
        font_(e[n], t, True, BLUE, False, a, b)
        e[n].paragraph_format.keep_with_next = True
    if "Verbatim Char" in names:
        font_(e["Verbatim Char"], 10, name_="Consolas")
    if "Block Text" in names:
        font_(e["Block Text"], 10, color=GRAY, after=10)
    for s in d.sections:
        s.page_width, s.page_height = Inches(8.5), Inches(11)
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(1)
        s.header_distance = s.footer_distance = Inches(0.5)
        s.gutter = 0
        p = s.footer.paragraphs[0] if s.footer.paragraphs else s.footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for kind, text_ in (("begin", None), (None, "PAGE"), ("end", None)):
            r = p.add_run()
            r.font.size = Pt(9)
            if kind:
                r._r.append(element_("w:fldChar", fldCharType=kind))
            else:
                i = element_("w:instrText")
                i.text = text_
                r._r.append(i)
    # figuras centradas, con su leyenda pegada y más chica
    for p in d.paragraphs:
        if p._p.findall(".//" + qn("w:drawing")):
            p.alignment, p.paragraph_format.keep_with_next = WD_ALIGN_PARAGRAPH.CENTER, True
            p.paragraph_format.space_before = Pt(6)
        elif re.match(r"(Figura|Figure) [AS]?\d+\.", p.text):
            p.paragraph_format.space_after = Pt(12)
            for r in p.runs:
                r.font.size = Pt(9.5)
    for f in d.inline_shapes:
        reason = f.width / f.height
        f.width = Inches(6.5 if reason > 1.8 else 4.8)
        f.height = int(f.width / reason)
    # tablas: ancho completo, bordes finos, encabezado marcado y repetido
    for t in d.tables:
        pr = t._tbl.tblPr
        for n in ("w:tblBorders", "w:tblW", "w:tblLayout"):
            for x in pr.findall(qn(n)):
                pr.remove(x)
        ncol = len(t.columns)
        length = [max([len(c.text) for c in col.cells] + [1]) for col in t.columns]
        word = [max([len(w) for c in col.cells for w in c.text.split()] + [1]) for col in t.columns]
        # cada columna, al menos lo que ocupa su palabra más larga; el resto, según cuánto texto tiene
        base = [min(150 * w + 260, 9360 // ncol) for w in word]
        weight = [min(a, 60) for a in length]
        width_ = [round(b + (9360 - sum(base)) * x / sum(weight)) for b, x in zip(base, weight)]
        t.autofit = False
        pr.append(element_("w:tblW", w=sum(width_), type="dxa"))
        b = element_("w:tblBorders")
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            b.append(element_("w:" + side, val="single", sz=4, space=0, color="BFBFBF"))
        pr.append(b)
        order = ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize", "tblW", "jc", "tblCellSpacing",
                 "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption", "tblDescription"]
        for x in sorted(list(pr), key=lambda x: order.index(x.tag.split("}")[1])):
            pr.remove(x)
            pr.append(x)
        for g, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), width_):
            g.set(qn("w:w"), str(w))
        for i, row in enumerate(t.rows):
            trp = row._tr.get_or_add_trPr()
            for x in trp.findall(qn("w:tblHeader")):
                trp.remove(x)
            trp.append(element_("w:cantSplit"))
            if i == 0:
                trp.append(element_("w:tblHeader"))
            for j in range(ncol):
                c = row.cells[j]
                tcp = c._tc.get_or_add_tcPr()
                for x in tcp.findall(qn("w:tcW")) + tcp.findall(qn("w:shd")):
                    tcp.remove(x)
                tcp.insert(0, element_("w:tcW", w=width_[j], type="dxa"))
                if i == 0:
                    tcp.append(element_("w:shd", val="clear", color="auto", fill="E8EDF3"))
                for p in c.paragraphs:
                    p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.keep_with_next = i < len(t.rows) - 1 and len(t.rows) < 14
                    for r in p.runs:
                        r.font.size = Pt(9.5)
                        if i == 0:
                            r.font.bold = True
        sig = t._tbl.getnext()
        if sig is not None and sig.tag == qn("w:p"):
            docx.text.paragraph.Paragraph(sig, d).paragraph_format.space_before = Pt(8)
    sort(d)
    c = d.core_properties
    c.author = c.last_modified_by = "wins58xp"
    c.title, c.language, c.comments, c.keywords = title_, {"es": "es-CL", "en": "en-US"}[tongue], "", ""
    c.created = c.modified = datetime.datetime(2026, 12, 24)


def main():
    for name_, tongue in PAIRS:
        text_ = open(os.path.join(HERE, name_ + ".md"), encoding="utf-8").read()
        title_ = re.match(r"# (.+)", text_)[1]
        text_ = re.sub(r"\[?\b(ANEXO|ARTICULO|ARTICLE|SUPPLEMENT)\.md\b(\]\(\1\.md\))?", r"\1.docx", text_)
        with tempfile.TemporaryDirectory() as tmp:
            md, sale = os.path.join(tmp, "a.md"), os.path.join(tmp, "a.docx")
            with open(md, "w", encoding="utf-8") as f:
                f.write(text_)
            subprocess.run(["pandoc", md, "-f", "gfm", "-t", "docx", "-o", sale, "--resource-path", HERE, "-M", "lang=" + {"es": "es-CL", "en": "en-US"}[tongue]], check=True)
            d = docx.Document(sale)
            repair(d, tongue, title_)
            d.save(os.path.join(HERE, name_ + ".docx"))
        print(f"{name_}.docx: {len(d.paragraphs)} párrafos, {len(d.tables)} tablas, {len(d.inline_shapes)} figuras")


main()
