"""Hace los Word del artículo y de su anexo, en los dos idiomas, a partir de los .md.

    python3 hacer_word.py      # necesita pandoc y python-docx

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

AQUI = os.path.dirname(os.path.abspath(__file__))
PARES = ("ARTICULO", "es"), ("ANEXO", "es"), ("ARTICLE", "en"), ("SUPPLEMENT", "en")
GRIS, AZUL = RGBColor(0x55, 0x55, 0x55), RGBColor(0x1F, 0x3A, 0x5F)


def elemento(nombre, **atributos):
    e = OxmlElement(nombre)
    for k, v in atributos.items():
        e.set(qn("w:" + k), str(v))
    return e


def fuente(estilo, tam, negrita=None, color=None, cursiva=None, antes=0, despues=6, nombre="Calibri", linea=None):
    estilo.font.name, estilo.font.size = nombre, Pt(tam)
    rf = estilo.element.get_or_add_rPr().get_or_add_rFonts()
    for a in list(rf.attrib):
        if a.endswith("Theme"):
            del rf.attrib[a]
    for a in ("ascii", "hAnsi", "cs", "eastAsia"):
        rf.set(qn("w:" + a), nombre)
    if negrita is not None:
        estilo.font.bold = negrita
    if cursiva is not None:
        estilo.font.italic = cursiva
    if color is not None:
        estilo.font.color.rgb = color
    if hasattr(estilo, "paragraph_format"):
        f = estilo.paragraph_format
        f.space_before, f.space_after = Pt(antes), Pt(despues)
        if linea:
            f.line_spacing = linea


def ordenar(d):
    """Pandoc deja algunas marcas fuera del orden que pide el formato de Word; aquí se ponen en su lugar."""
    def primero(padre, *nombres):
        for n in reversed(nombres):
            for x in padre.findall(qn("w:" + n)):
                padre.remove(x)
                padre.insert(0, x)
    ajustes = d.settings.element
    primero(ajustes, "writeProtection", "view", "zoom")
    for p in d.element.iter(qn("w:pPr")):
        primero(p, "pStyle", "keepNext", "keepLines", "pageBreakBefore")
    for x in d.styles.element.iter(qn("w:style")):
        for n in ("pPr", "rPr", "tblPr", "trPr", "tcPr", "tblStylePr"):
            for y in x.findall(qn("w:" + n)):
                x.remove(y)
                x.append(y)
        for y in x.iter(qn("w:rPr"), qn("w:pPr")):
            y.text = None
    for x in d.part.numbering_part.element.iter(qn("w:nsid")):
        x.set(qn("w:val"), x.get(qn("w:val")).zfill(8))


def arreglar(d, lengua, titulo):
    e = {s.name[:1].upper() + s.name[1:]: s for s in d.styles}
    nombres = set(e)
    for n in ("Normal", "Body Text", "First Paragraph"):
        if n in nombres:
            fuente(e[n], 11, despues=7, linea=1.12)
    if "Compact" in nombres:
        fuente(e["Compact"], 11, despues=3, linea=1.08)
    for n, t, a, b in (("Heading 1", 20, 0, 10), ("Heading 2", 15, 18, 6), ("Heading 3", 12.5, 12, 4)):
        fuente(e[n], t, True, AZUL, False, a, b)
        e[n].paragraph_format.keep_with_next = True
    if "Verbatim Char" in nombres:
        fuente(e["Verbatim Char"], 10, nombre="Consolas")
    if "Block Text" in nombres:
        fuente(e["Block Text"], 10, color=GRIS, despues=10)
    for s in d.sections:
        s.page_width, s.page_height = Inches(8.5), Inches(11)
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(1)
        s.header_distance = s.footer_distance = Inches(0.5)
        s.gutter = 0
        p = s.footer.paragraphs[0] if s.footer.paragraphs else s.footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for tipo, texto in (("begin", None), (None, "PAGE"), ("end", None)):
            r = p.add_run()
            r.font.size = Pt(9)
            if tipo:
                r._r.append(elemento("w:fldChar", fldCharType=tipo))
            else:
                i = elemento("w:instrText")
                i.text = texto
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
        razon = f.width / f.height
        f.width = Inches(6.5 if razon > 1.8 else 4.8)
        f.height = int(f.width / razon)
    # tablas: ancho completo, bordes finos, encabezado marcado y repetido
    for t in d.tables:
        pr = t._tbl.tblPr
        for n in ("w:tblBorders", "w:tblW", "w:tblLayout"):
            for x in pr.findall(qn(n)):
                pr.remove(x)
        ncol = len(t.columns)
        largo = [max([len(c.text) for c in col.cells] + [1]) for col in t.columns]
        palabra = [max([len(w) for c in col.cells for w in c.text.split()] + [1]) for col in t.columns]
        # cada columna, al menos lo que ocupa su palabra más larga; el resto, según cuánto texto tiene
        base = [min(150 * w + 260, 9360 // ncol) for w in palabra]
        peso = [min(a, 60) for a in largo]
        ancho = [round(b + (9360 - sum(base)) * x / sum(peso)) for b, x in zip(base, peso)]
        t.autofit = False
        pr.append(elemento("w:tblW", w=sum(ancho), type="dxa"))
        b = elemento("w:tblBorders")
        for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
            b.append(elemento("w:" + lado, val="single", sz=4, space=0, color="BFBFBF"))
        pr.append(b)
        orden = ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize", "tblW", "jc", "tblCellSpacing",
                 "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption", "tblDescription"]
        for x in sorted(list(pr), key=lambda x: orden.index(x.tag.split("}")[1])):
            pr.remove(x)
            pr.append(x)
        for g, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), ancho):
            g.set(qn("w:w"), str(w))
        for i, fila in enumerate(t.rows):
            trp = fila._tr.get_or_add_trPr()
            for x in trp.findall(qn("w:tblHeader")):
                trp.remove(x)
            trp.append(elemento("w:cantSplit"))
            if i == 0:
                trp.append(elemento("w:tblHeader"))
            for j in range(ncol):
                c = fila.cells[j]
                tcp = c._tc.get_or_add_tcPr()
                for x in tcp.findall(qn("w:tcW")) + tcp.findall(qn("w:shd")):
                    tcp.remove(x)
                tcp.insert(0, elemento("w:tcW", w=ancho[j], type="dxa"))
                if i == 0:
                    tcp.append(elemento("w:shd", val="clear", color="auto", fill="E8EDF3"))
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
    ordenar(d)
    c = d.core_properties
    c.author = c.last_modified_by = "wins58xp"
    c.title, c.language, c.comments, c.keywords = titulo, {"es": "es-CL", "en": "en-US"}[lengua], "", ""
    c.created = c.modified = datetime.datetime(2026, 12, 24)


def main():
    for nombre, lengua in PARES:
        texto = open(os.path.join(AQUI, nombre + ".md"), encoding="utf-8").read()
        titulo = re.match(r"# (.+)", texto)[1]
        texto = re.sub(r"\[?\b(ANEXO|ARTICULO|ARTICLE|SUPPLEMENT)\.md\b(\]\(\1\.md\))?", r"\1.docx", texto)
        with tempfile.TemporaryDirectory() as tmp:
            md, sale = os.path.join(tmp, "a.md"), os.path.join(tmp, "a.docx")
            with open(md, "w", encoding="utf-8") as f:
                f.write(texto)
            subprocess.run(["pandoc", md, "-f", "gfm", "-t", "docx", "-o", sale, "--resource-path", AQUI, "-M", "lang=" + {"es": "es-CL", "en": "en-US"}[lengua]], check=True)
            d = docx.Document(sale)
            arreglar(d, lengua, titulo)
            d.save(os.path.join(AQUI, nombre + ".docx"))
        print(f"{nombre}.docx: {len(d.paragraphs)} párrafos, {len(d.tables)} tablas, {len(d.inline_shapes)} figuras")


main()
