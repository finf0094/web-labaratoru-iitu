"""Build common/reference.docx — the Word style template used by pandoc.

Starts from pandoc's default reference document and restyles it to typical
university report requirements: Times New Roman 12 pt, 1.5 line spacing,
justified body text, 2 cm / 3 cm margins, black headings, bordered tables.
"""
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Times New Roman"
CURRENT = {"font": FONT}
# Profiles: "default" for PW1–PW5; "pw6" follows the PW6 assignment (A4, 20 mm margins,
# 12 pt text, 14 pt task headings, single spacing, justified text).
PROFILES = {
    "default": {"out": "reference.docx", "margins_cm": (2, 2, 3, 1.5), "line": 1.5, "h1": 14, "h2": 13},
    "pw6": {"out": "reference-pw6.docx", "margins_cm": (2, 2, 2, 2), "line": 1.0, "h1": 14, "h2": 12},
    # PW8: the template of the Bulletin of EKTU (Palatino Linotype 10 pt, 30 mm margins, 1 cm indent).
    "ektu": {"out": "reference-ektu.docx", "margins_cm": (3, 3, 3, 3), "line": 1.0, "h1": 10, "h2": 10,
             "font": "Palatino Linotype", "size": 10, "indent": 1.0, "title": 12},
    # End of Term (diploma): TNR 12, single spacing, margins top 20, bottom 25, left 30, right 10 mm.
    "diploma": {"out": "reference-diploma.docx", "margins_cm": (2, 2.5, 3, 1), "line": 1.0, "h1": 14, "h2": 12},
}


def set_font(style, size=None, bold=None, italic=None):
    FONT = CURRENT["font"]
    style.font.name = FONT
    style.font.color.rgb = RGBColor(0, 0, 0)
    rpr = style.element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.append(fonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(attr), FONT)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        fonts.attrib.pop(qn(attr), None)
    if size is not None:
        style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if italic is not None:
        style.font.italic = italic


def table_borders(style):
    tblpr = style.element.find(qn("w:tblPr"))
    if tblpr is None:
        tblpr = OxmlElement("w:tblPr")
        style.element.append(tblpr)
    old = tblpr.find(qn("w:tblBorders"))
    if old is not None:
        tblpr.remove(old)
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "000000")
        borders.append(el)
    tblpr.append(borders)


def main():
    profile = PROFILES[sys.argv[1] if len(sys.argv) > 1 else "default"]
    CURRENT["font"] = profile.get("font", FONT)
    body = profile.get("size", 12)
    OUT = Path(__file__).with_name(profile["out"])
    subprocess.run(
        ["pandoc", "-o", str(OUT), "--print-default-data-file", "reference.docx"],
        check=True,
    )
    doc = Document(str(OUT))

    for section in doc.sections:
        section.page_height, section.page_width = Cm(29.7), Cm(21.0)
        top, bottom, left, right = profile["margins_cm"]
        section.top_margin, section.bottom_margin = Cm(top), Cm(bottom)
        section.left_margin, section.right_margin = Cm(left), Cm(right)

    styles = {s.name: s for s in doc.styles}
    for name in ("Normal", "Body Text", "First Paragraph", "Compact"):
        if name in styles:
            st = styles[name]
            set_font(st, body)
            pf = st.paragraph_format
            pf.line_spacing = profile["line"] if name != "Compact" else min(profile["line"], 1.15)
            pf.space_before, pf.space_after = Pt(0), Pt(6 if name != "Compact" else 0)
            if name in ("Body Text", "First Paragraph"):
                pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                pf.first_line_indent = Cm(profile.get("indent", 1.25))
            if name == "Compact":  # used in table cells and tight lists: no indent
                pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
                pf.first_line_indent = Cm(0)

    sizes = {"Title": profile.get("title", 16), "Subtitle": profile.get("title", 14),
             "Heading 1": profile["h1"], "Heading 2": profile["h2"],
             "Heading 3": min(12, body), "Heading 4": min(12, body)}
    for name, size in sizes.items():
        st = styles[name]
        set_font(st, size, bold=True, italic=False)
        st.paragraph_format.space_before = Pt(12)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.keep_with_next = True
        if name in ("Title", "Subtitle"):
            st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for name in ("Author", "Date", "Abstract"):
        if name in styles:
            set_font(styles[name], body)
            styles[name].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for name in ("Table Caption", "Image Caption", "Caption"):
        if name in styles:
            set_font(styles[name], body, bold=False, italic=False)

    if "Bibliography" in styles:
        st = styles["Bibliography"]
        set_font(st, body)
        st.paragraph_format.line_spacing = 1.15
        st.paragraph_format.space_after = Pt(4)

    if "Table" in styles:
        st = styles["Table"]
        set_font(st, min(11, body))
        table_borders(st)

    for name in ("Source Code", "Verbatim Char"):
        if name in styles:
            styles[name].font.size = Pt(10)

    doc.save(str(OUT))
    print(f"written {OUT}")


if __name__ == "__main__":
    sys.exit(main())
