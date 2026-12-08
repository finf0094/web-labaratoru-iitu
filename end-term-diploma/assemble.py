"""Post-build step for the end-of-term document (called by build.sh with the pandoc output path).

1. Takes the university template of the 5 title pages (template/title_pages_2026_template.docx), keeps the
   title page, the "Approved" page, the assignment (2 pages) and the writing schedule, and fills them for
   this diploma topic.
2. Appends the body built by pandoc (abstracts, contents, abbreviations, introduction, chapter 1,
   conclusion, references, appendices).
3. Sets the body page format (margins 30/20/10/25 mm) and page numbers in the footer.
4. Converts the result to PDF with LibreOffice, finds the page of every heading and writes the real page
   numbers into the CONTENTS table, and the numbers of pages, tables, figures, references and appendices
   into the abstract.
"""
import copy
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt
from docxcompose.composer import Composer

HERE = Path(__file__).parent
TEMPLATE = HERE / "template" / "title_pages_2026_template.docx"
TOPIC = ("Development of a Web-Based System for Written and Oral Online Examinations "
         "with Adaptive Proctoring under Unstable Internet Conditions")
STUDENT = "Kulush A."
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def set_text(p, new):
    """Replace the text of a paragraph, keeping the formatting of its first text run."""
    runs = [r for r in p.runs if r.text]
    if not runs:
        p.add_run(new)
        return
    runs[0].text = new
    for r in runs[1:]:
        r.text = ""


def replace_in(p, old, new):
    full = "".join(r.text for r in p.runs)
    if old not in full:
        return False
    for r in p.runs:  # try inside one run first, to keep mixed formatting
        if old in r.text:
            r.text = r.text.replace(old, new)
            return True
    set_text(p, full.replace(old, new))
    return True


def title_pages():
    d = Document(TEMPLATE)
    body = d.element.body
    kids = list(body.iterchildren())
    # keep everything up to the end of the writing schedule (the paragraph that closes its section),
    # i.e. up to the first paragraph before "АННОТАЦИЯ"; drop the sample abstract and contents.
    cut = next(i for i, el in enumerate(kids) if "АННОТАЦИЯ" in "".join(t.text or "" for t in el.iter(W + "t")))
    for el in kids[cut:]:
        if el.tag != W + "sectPr":
            body.remove(el)
    paras = d.paragraphs
    compact = lambda t: re.sub(r"\s+", "", t)
    for p in paras:
        t, c = p.text, compact(p.text)
        runs = p.runs
        if c == "SabekovK.R.IssayevR.E.IvanovB.M." or c == "SabekovK.R.,IssayevR.E.,IvanovB.M.":
            set_text(p, STUDENT)
        elif "Development of an Information S" in t:
            replace_in(p, "Development of an Information Ssystem of the Enterprise", TOPIC) or \
                replace_in(p, "Development of an Information System of the Enterprise", TOPIC)
        elif c.startswith("Almaty20"):
            set_text(p, "Almaty 2026")
        elif c.startswith("Student:") and "Issayev" in c:  # signature line of the writing schedule
            texts = [r.text for r in runs]
            i_iss = next(i for i, x in enumerate(texts) if "Issayev" in x)
            i_res = next(i for i, x in enumerate(texts) if x == "Research")
            i_st2 = max(i for i in range(i_iss) if texts[i] == "Student:")
            for r in runs[i_st2:i_res]:
                r.text = ""
            runs[i_res].text = "\nResearch"  # keep the supervisor on its own line
            for r in runs:
                if "Sabekov K.R." in r.text:
                    r.text = r.text.replace("Sabekov K.R.", STUDENT)
                elif r.text == "Adamova":
                    r.text = "______________"
                elif r.text == "R.T.":
                    r.text = ""
        elif c.startswith("Doneby:"):
            for r in runs:
                if "Sabekov" in r.text:
                    r.text = r.text.replace("Sabekov", "Kulush")
                elif r.text == "K.R.":
                    r.text = "A."
        elif c.startswith("ResearchSupervisor:Adamova"):
            for r in runs:
                if "Adamova" in r.text:
                    r.text = r.text.replace("Adamova", "______________")
                elif r.text == "R.T.":
                    r.text = ""
        elif c in ("IssayevR.E.", "IvanovB.M."):
            set_text(p, "")
    # blank the «»20 / (signature) lines of the removed co-authors (2nd and 3rd pair after "Done by")
    i0 = next(i for i, p in enumerate(paras) if compact(p.text).startswith("Doneby:"))
    pairs = [i for i in range(i0 + 1, len(paras)) if compact(paras[i].text) in ("«»20", "(signature)")]
    for i in pairs[2:6]:
        set_text(paras[i], "")
    # initial data and the list of issues of the assignment
    for i, p in enumerate(paras):
        if p.text.strip() == "Diploma Work/Project initial data":
            set_text(paras[i + 1], "Source code and documentation of the exam platform; results of the network-emulation "
                                   "experiment (31 runs, load test with 1 000 simulated students); systematic review of "
                                   "43 studies (PRISMA 2020); data on 13 analogue systems.")
        if p.text.strip().startswith("Details of computations and explanations"):
            set_text(paras[i + 1], "1) analysis of the subject area and of analogues; 2) functional and technical "
                                   "requirements; 3) design and development of the system; 4) experimental evaluation; "
                                   "5) economic effectiveness.")
    return d


def footer_page_numbers(section):
    section.footer.is_linked_to_previous = False
    p = section.footer.paragraphs[0] if section.footer.paragraphs else section.footer.add_paragraph()
    p.text = ""
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if kind:
            f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), kind); run._r.append(f)
        else:
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = txt; run._r.append(it)
    run.font.size = Pt(12); run.font.name = "Times New Roman"


def style_body(doc):
    st = doc.styles
    if "Centered Heading" in [s.name for s in st]:
        s = st["Centered Heading"]
        s.font.bold = True; s.font.size = Pt(12); s.font.name = "Times New Roman"
        s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        s.paragraph_format.space_after = Pt(6); s.paragraph_format.first_line_indent = Mm(0)


def to_pdf(docx_path, outdir):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", outdir, str(docx_path)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return Path(outdir) / (Path(docx_path).stem + ".pdf")


def pdf_pages(pdf):
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return txt.split("\f")


def fix_tables(doc):
    """Full-width layout for the CONTENTS and abbreviations tables (no borders)."""
    from docx.shared import Cm
    for t in doc.tables:
        first = t.rows[0].cells
        txt = " ".join(c.text for c in first)
        if "List of terms" in txt or "INTRODUCTION" in " ".join(c.text for r in t.rows for c in r.cells[:2]):
            widths = [Cm(1.6), Cm(13.4), Cm(1.5)]
            for el in t._tbl.tblPr.findall(qn("w:tblBorders")):
                t._tbl.tblPr.remove(el)
            brd = OxmlElement("w:tblBorders")
            for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
                e = OxmlElement(f"w:{side}"); e.set(qn("w:val"), "nil"); brd.append(e)
            t._tbl.tblPr.append(brd)
        elif first[0].text.strip() == "API":
            widths = [Cm(3.4), Cm(13.1)]
        else:
            widths = auto_widths(t, 16.5)
        t.autofit = False
        tblW = t._tbl.tblPr.find(qn("w:tblW"))
        if tblW is not None:
            tblW.set(qn("w:type"), "dxa"); tblW.set(qn("w:w"), str(int(sum(w.twips for w in widths))))
        grid = t._tbl.tblGrid
        for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
            gc.set(qn("w:w"), str(int(w.twips)))
        for row in t.rows:
            for cell, w in zip(row.cells, widths):
                cell.width = w


def auto_widths(t, total_cm):
    """Column widths from the text: no column narrower than its longest word, the rest by text length."""
    from docx.shared import Cm
    n = len(t.columns)
    cols = [[r.cells[j].text for r in t.rows if j < len(r.cells)] for j in range(n)]
    min_w = [max(len(w) for c in col for w in (c.split() or [""])) * 0.21 + 0.45 for col in cols]
    weight = [min(sum(len(c) for c in col) / max(len(col), 1), 60) + 1 for col in cols]
    rest = max(total_cm - sum(min_w), 0)
    return [Cm(m + rest * w / sum(weight)) for m, w in zip(min_w, weight)]


def label(page_text, default):
    """The printed page number: the last non-empty line of the page if it is a number."""
    lines = [x.strip() for x in page_text.splitlines() if x.strip()]
    return int(lines[-1]) if lines and lines[-1].isdigit() else default


def fill_numbers(doc_path):
    doc = Document(doc_path)
    entries = {}
    for t in doc.tables:
        for row in t.rows:
            cells = [c.text.strip() for c in row.cells]
            if cells and re.fullmatch(r"§P\d\d", cells[-1]):
                entries[cells[-1]] = (cells[0] + " " + cells[1]).strip()
    text = "\n".join(p.text for p in doc.paragraphs)
    n_tables = len(set(re.findall(r"^Table ([A-Z]?\.?\d+) –", text, re.M)))
    n_figs = len(set(re.findall(r"^Figure ([A-Z]?\.?\d+) –", text, re.M)))
    n_refs = len([p for p in doc.paragraphs if p.style.name == "Bibliography"])
    # counts first: long placeholders like §FIGURES would otherwise reflow the abstract page
    counts = {"§TABLES": str(n_tables), "§FIGURES": str(n_figs), "§REFS": str(n_refs), "§APPS": "2"}
    for t in doc.element.body.iter(W + "t"):
        if t.text and "§" in t.text:
            for k, v in counts.items():
                t.text = t.text.replace(k, v)
    doc.save(doc_path)
    doc = Document(doc_path)
    with tempfile.TemporaryDirectory() as tmp:
        pages = pdf_pages(to_pdf(doc_path, tmp))
    norm = lambda s: re.sub(r"\s+", " ", s).strip().lower()
    contents_page = next(i for i, pg in enumerate(pages) if "CONTENTS" in pg)
    found = {}
    start = contents_page + 1
    for key, title in sorted(entries.items()):  # headings appear in contents order
        full = norm(title)
        head = full[:45]
        for i in range(start, len(pages)):
            lines = [norm(x) for x in pages[i].splitlines() if x.strip()]
            # a heading is a line of its own: the whole title, or its start for long titles
            if any(l == full or (len(full) > 45 and l.startswith(head)) for l in lines):
                found[key] = label(pages[i], i + 1)
                start = i
                break
    n_pages = len(pages) - (0 if pages[-1].strip() else 1)  # split("\f") leaves an empty tail
    vals = {"§PG": str(n_pages)}
    vals.update({k: str(v) for k, v in found.items()})
    missing = [entries[k] for k in entries if k not in found]
    for t in doc.element.body.iter(W + "t"):
        if t.text and "§" in t.text:
            for k, v in vals.items():
                t.text = t.text.replace(k, v)
    doc.save(doc_path)
    print(f"contents: {len(found)}/{len(entries)} headings found; pages={n_pages} tables={n_tables} "
          f"figures={n_figs} refs={n_refs}" + (f"; missing: {missing}" if missing else ""))


def main(body_path):
    body_path = Path(body_path)
    body = Document(body_path)
    style_body(body)
    fix_tables(body)
    tp = title_pages()
    # the template's last section (after the schedule) becomes the body section
    last = tp.sections[-1]
    last.left_margin, last.top_margin, last.right_margin, last.bottom_margin = Mm(30), Mm(20), Mm(10), Mm(25)
    last.page_width, last.page_height = Mm(210), Mm(297)
    sp = last._sectPr
    for c in sp.findall(qn("w:cols")):
        sp.remove(c)
    cols = OxmlElement("w:cols"); cols.set(qn("w:num"), "1"); cols.set(qn("w:space"), "708"); sp.append(cols)
    for t in sp.findall(qn("w:type")):
        t.set(qn("w:val"), "nextPage")
    for tag in ("w:titlePg", "w:vAlign"):
        for el in sp.findall(qn(tag)):
            sp.remove(el)
    footer_page_numbers(last)
    comp = Composer(tp)
    comp.append(body)
    comp.save(body_path)
    fill_numbers(body_path)


if __name__ == "__main__":
    main(sys.argv[1])
