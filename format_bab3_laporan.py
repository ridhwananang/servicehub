import os
import re
import shutil
import docx
from docx import Document
from docx.shared import Cm, Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
from PIL import Image

SRC_DOCX = "LAPORAN BAB III (PROGRESS).docx"
OUT_DOCX = "LAPORAN BAB III (REVISI AQUOS PLATINUM).docx"
BACKUP_DOCX = "LAPORAN BAB III (PROGRESS) - BACKUP.docx"

# 1. Create backup once
if not os.path.exists(BACKUP_DOCX):
    shutil.copy2(SRC_DOCX, BACKUP_DOCX)
    print(f"Created backup: {BACKUP_DOCX}")

orig = Document(BACKUP_DOCX)

# Foreign terms to italicize (case-insensitive whole-word/phrase matching)
# Carefully curated so proper brand names (Aquos Platinum, Sharp, PostgreSQL, Laravel, React, Groq, Gemini, Excel, Google Maps, WhatsApp) stay upright unless part of a foreign phrase.
FOREIGN_PHRASES = [
    "Unified Modeling Language",
    "Activity Diagram",
    "Use Case Diagram",
    "Use Case",
    "Sequence Diagram",
    "Entity-Relationship Diagram",
    "Progressive Web App",
    "Vision-Language Model",
    "Optical Character Recognition",
    "Natural Language Processing",
    "Role-Based Access Control",
    "Data Transfer Object",
    "Human-in-the-Loop",
    "Blackbox Testing",
    "Single-Column B-Tree Index",
    "Composite B-Tree Index",
    "Unique Constraint Index",
    "Primary Key Index",
    "Surrogate Primary Key",
    "Physical Data Model",
    "Partial Functional Dependency",
    "Full Functional Dependency",
    "Transitive Functional Dependency",
    "Functional Dependency",
    "Unnormalized Form",
    "First Normal Form",
    "Second Normal Form",
    "Third Normal Form",
    "Normal Form",
    "Primary Key",
    "Foreign Key",
    "Unique Key",
    "Candidate Key",
    "Alternate Key",
    "Repeating Group",
    "Atomic Value",
    "Cloud Storage",
    "Service Center",
    "Mainwork Center",
    "Double Entry",
    "System Design",
    "Landing Page",
    "Serial Number",
    "Free Service",
    "Cascade Delete",
    "Audit Trail",
    "Memory Leak",
    "Bicubic Smoothing",
    "Discrete Cosine Transform",
    "Aspect Ratio Scaling",
    "Combined Fragment",
    "Strategy Pattern",
    "Form Request Validation",
    "Multipart Form Data",
    "Flash Message",
    "Client-Side",
    "Off-Screen",
    "Real-Time",
    "Auto-Fill",
    "Auto-Populate",
    "Human Error",
    "Spatial-Semantic Awareness",
    "Layout Awareness",
    "Joint Embedding Space",
    "High Availability",
    "Vendor Lock-In",
    "Multi-Provider",
    "Multi-Select",
    "Checklist",
    "Spreadsheet",
    "Swimlane",
    "Workflow",
    "Web App",
    "Dashboard",
    "Wireframe",
    "Flowchart",
    "Pseudocode",
    "Database",
    "Framework",
    "Middleware",
    "Controller",
    "Endpoint",
    "Payload",
    "System Prompt",
    "Prompt",
    "Timeout",
    "Fallback",
    "Passkey",
    "Smartphone",
    "Browser",
    "Storage",
    "Bucket",
    "Nullable",
    "Identity",
    "Timestamp",
    "Timestamps",
    "Parsing",
    "Regex",
    "Resampling",
    "Review",
    "Offline",
    "Online",
    "Upload",
    "Download",
    "Export",
    "Filter",
    "Filtering",
    "Login",
    "Logout",
    "Modal",
    "Toast",
    "Email",
    "Toggle",
    "Update",
    "Insert",
    "Delete",
    "As-Is",
    "To-Be",
    "Overhaul",
    "Default",
    "String",
    "Array",
    "Integer",
    "Redirect",
    "Request",
    "Response",
    "Validation",
    "Nullability",
    "Optionality",
    "Indexing",
    "Query",
    "Pipeline",
    "Skewness",
    "Open-Weights",
    "Lossy Compression",
    "Visit",
    "Completion",
    "Header",
    "Footer",
    "Avatar",
    "Drop-Down",
    "Dropdown",
    "Native",
    "Hybrid",
    "Relational-Document",
    "Single Attribute",
    "Composite Key",
    "Surrogate",
    "Natural Identifier",
    "Master Entity",
    "Transaction Entity",
    "Crow's Foot",
    "Child Table",
    "Parent Table",
    "Physical Delete",
    "Hard Delete",
    "Bottleneck",
    "Open-Source",
    "Error",
]
FOREIGN_PHRASES = sorted(set(FOREIGN_PHRASES), key=len, reverse=True)
FOREIGN_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_])(" + "|".join(re.escape(p) for p in FOREIGN_PHRASES) + r")(?![A-Za-z0-9_])",
    re.IGNORECASE,
)


def clean_text(s: str) -> str:
    if not s:
        return ""
    s = re.sub(r"\s+", " ", s).strip()
    replacements = [
        ("ServerHub", "Aquos Platinum"),
        ("ServiceHub (Aquos Platinum)", "Aquos Platinum"),
        ("sistem pelaporan teknisi ServiceHub", "sistem Aquos Platinum"),
        ("Sistem Pelaporan Teknisi ServiceHub", "Sistem Aquos Platinum"),
        ("ServiceHub", "Aquos Platinum"),
        ("Laravel 11", "Laravel 13"),
        ("p0065nyimpanan", "penyimpanan"),
        ("Naman lengkap", "Nama lengkap"),
        ("konsume", "konsumen"),
        ("konsumenn", "konsumen"),
        ("formulir manua ", "formulir manual "),
        ("formulir manua", "formulir manual"),
        ("create_at / update_at", "created_at / updated_at"),
        ("yaitu tabel users (13 kolom fisik) dan tabel users (13 kolom fisik)", "yaitu tabel users (13 kolom fisik)"),
        ("mempertegas spesifikasi teknis", "Untuk mempertegas spesifikasi teknis"),
        ("Antar Muka", "Antarmuka"),
    ]
    for old, new in replacements:
        s = s.replace(old, new)
    return s


def add_page_number_field(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def set_run_font(run, size=12, bold=False, italic=False, color=None):
    run.font.name = "Times New Roman"
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    rFonts.set(qn("w:cs"), "Times New Roman")
    rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color


def add_formatted_runs(p, text, size=12, base_bold=False, base_italic=False, auto_italic=True):
    if not auto_italic:
        r = p.add_run(text)
        set_run_font(r, size=size, bold=base_bold, italic=base_italic)
        return

    pos = 0
    for m in FOREIGN_PATTERN.finditer(text):
        if m.start() > pos:
            r = p.add_run(text[pos:m.start()])
            set_run_font(r, size=size, bold=base_bold, italic=base_italic)
        r_it = p.add_run(m.group(0))
        set_run_font(r_it, size=size, bold=base_bold, italic=True)
        pos = m.end()
    if pos < len(text):
        r = p.add_run(text[pos:])
        set_run_font(r, size=size, bold=base_bold, italic=base_italic)


def style_paragraph(
    p,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    line_spacing=1.5,
    space_before=0,
    space_after=6,
    left_indent_cm=0,
    first_line_indent_cm=0,
    keep_with_next=False,
):
    pf = p.paragraph_format
    pf.alignment = align
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    if left_indent_cm:
        pf.left_indent = Cm(left_indent_cm)
    if first_line_indent_cm:
        pf.first_line_indent = Cm(first_line_indent_cm)
    pf.keep_with_next = keep_with_next


def add_para(
    doc,
    text,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    size=12,
    bold=False,
    italic=False,
    line_spacing=1.5,
    space_before=0,
    space_after=6,
    left_indent_cm=0,
    hanging_cm=0,
    keep_with_next=False,
    auto_italic=True,
):
    p = doc.add_paragraph()
    style_paragraph(
        p,
        align=align,
        line_spacing=line_spacing,
        space_before=space_before,
        space_after=space_after,
        left_indent_cm=left_indent_cm,
        keep_with_next=keep_with_next,
    )
    if hanging_cm:
        p.paragraph_format.first_line_indent = Cm(-hanging_cm)
    add_formatted_runs(p, text, size=size, base_bold=bold, base_italic=italic, auto_italic=auto_italic)
    return p


def add_heading_item(doc, prefix, title, level=1, space_before=10, space_after=4):
    """
    Panduan PDF hierarchy:
    level 1: '1. Sub Bab' (left=0, hang=0.6cm)
    level 2: 'a. Sub-sub bab' (left=0.6cm, hang=0.6cm)
    level 3: '1) Sub-sub sub bab' (left=1.2cm, hang=0.6cm)
    level 4: 'a) ...' (left=1.8cm, hang=0.6cm)
    """
    left_map = {1: 0.6, 2: 1.2, 3: 1.8, 4: 2.4}
    left_cm = left_map.get(level, 0.6)
    p = doc.add_paragraph()
    style_paragraph(
        p,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        line_spacing=1.5,
        space_before=space_before,
        space_after=space_after,
        left_indent_cm=left_cm,
        keep_with_next=True,
    )
    p.paragraph_format.first_line_indent = Cm(-0.6)
    r_pre = p.add_run(f"{prefix}\t")
    set_run_font(r_pre, size=12, bold=True)
    add_formatted_runs(p, title, size=12, base_bold=True, auto_italic=True)
    return p


def add_list_item(doc, marker, text, level=1, bold_lead=None):
    """
    Formatted list item matching PDF hierarchy:
    level 1: 0.6cm indent, hanging 0.6cm (under '1.' or 'a.')
    level 2: 1.2cm indent, hanging 0.6cm (under 'a.')
    level 3: 1.8cm indent, hanging 0.6cm (under '1)')
    level 4: 2.4cm indent, hanging 0.6cm (under 'a)')
    """
    left_cm = 0.6 * level
    p = doc.add_paragraph()
    style_paragraph(
        p,
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        line_spacing=1.5,
        space_before=0,
        space_after=4,
        left_indent_cm=left_cm,
    )
    p.paragraph_format.first_line_indent = Cm(-0.6)
    r_m = p.add_run(f"{marker}\t")
    set_run_font(r_m, size=12, bold=False)
    if bold_lead:
        add_formatted_runs(p, bold_lead, size=12, base_bold=True, auto_italic=True)
        add_formatted_runs(p, text, size=12, base_bold=False, auto_italic=True)
    else:
        add_formatted_runs(p, text, size=12, base_bold=False, auto_italic=True)
    return p


def add_image_with_caption(doc, img_path, caption_text, max_width_cm=13.5, max_height_cm=17.5):
    with Image.open(img_path) as im:
        w_px, h_px = im.size
    aspect = h_px / w_px
    width_cm = max_width_cm
    height_cm = width_cm * aspect
    if height_cm > max_height_cm:
        height_cm = max_height_cm
        width_cm = height_cm / aspect

    p_img = doc.add_paragraph()
    style_paragraph(
        p_img,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=1.0,
        space_before=6,
        space_after=3,
        keep_with_next=True,
    )
    run_img = p_img.add_run()
    run_img.add_picture(img_path, width=Cm(width_cm))

    p_cap = doc.add_paragraph()
    style_paragraph(
        p_cap,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=1.5,
        space_before=0,
        space_after=8,
    )
    add_formatted_runs(p_cap, caption_text, size=12, base_bold=True, auto_italic=True)


def cm_to_dxa(cm_val: float) -> int:
    return int(round(cm_val * 566.929))


def set_cell_margins(cell, top=80, bottom=80, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    existing = tcPr.find(qn("w:tcMar"))
    if existing is not None:
        tcPr.remove(existing)
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_cell_width_dxa(cell, dxa_val: int):
    tcPr = cell._tc.get_or_add_tcPr()
    existing = tcPr.find(qn("w:tcW"))
    if existing is not None:
        tcPr.remove(existing)
    tcW = OxmlElement("w:tcW")
    tcW.set(qn("w:w"), str(dxa_val))
    tcW.set(qn("w:type"), "dxa")
    tcPr.append(tcW)


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    existing = tcPr.find(qn("w:shd"))
    if existing is not None:
        tcPr.remove(existing)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_bottom_border(cell, color="475569", sz="8"):
    tcPr = cell._tc.get_or_add_tcPr()
    existing = tcPr.find(qn("w:tcBorders"))
    if existing is not None:
        tcPr.remove(existing)
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f"</w:tcBorders>"
    )
    tcPr.append(tcBorders)


def enforce_fixed_table_widths(table, col_widths_cm):
    tblPr = table._tbl.tblPr
    for tag in ("w:tblW", "w:tblLayout"):
        el = tblPr.find(qn(tag))
        if el is not None:
            tblPr.remove(el)
    total_dxa = sum(cm_to_dxa(w) for w in col_widths_cm)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(total_dxa))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)

    tblLayout = OxmlElement("w:tblLayout")
    tblLayout.set(qn("w:type"), "fixed")
    tblPr.append(tblLayout)

    tblGrid = table._tbl.tblGrid
    for gc in list(tblGrid):
        tblGrid.remove(gc)
    for w in col_widths_cm:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(cm_to_dxa(w)))
        tblGrid.append(gc)


def set_table_borders(table, color="64748B"):
    tblPr = table._tbl.tblPr
    existing = tblPr.find(qn("w:tblBorders"))
    if existing is not None:
        tblPr.remove(existing)
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="8" w:space="0" w:color="334155"/>'
        f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="334155"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def add_styled_table(
    doc,
    title_text,
    headers,
    rows,
    col_widths_cm=None,
    font_size=10,
    no_italic_cols=None,
    center_cols=None,
    left_indent_cm=0,
):
    no_italic_cols = set(no_italic_cols or [])
    center_cols = set(center_cols or [])
    if col_widths_cm is None:
        col_widths_cm = [14.0 / len(headers)] * len(headers)

    p_title = doc.add_paragraph()
    style_paragraph(
        p_title,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=1.5,
        space_before=8,
        space_after=4,
        keep_with_next=True,
    )
    add_formatted_runs(p_title, title_text, size=12, base_bold=True, auto_italic=True)

    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    enforce_fixed_table_widths(table, col_widths_cm)
    set_table_borders(table)

    pad_x = 75 if len(headers) >= 7 else 95
    pad_y = 70 if len(headers) >= 7 else 80

    # Header row
    hdr_tr = table.rows[0]._tr
    hdr_trPr = hdr_tr.get_or_add_trPr()
    hdr_trPr.append(OxmlElement("w:tblHeader"))
    hdr_trPr.append(OxmlElement("w:cantSplit"))

    for c_idx, h_text in enumerate(headers):
        cell = table.rows[0].cells[c_idx]
        set_cell_width_dxa(cell, cm_to_dxa(col_widths_cm[c_idx]))
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, "E2E8F0")
        set_cell_bottom_border(cell, color="475569", sz="8")
        set_cell_margins(cell, top=pad_y + 10, bottom=pad_y + 10, left=pad_x, right=pad_x)
        p = cell.paragraphs[0]
        style_paragraph(p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_before=0, space_after=0)
        add_formatted_runs(p, h_text, size=font_size, base_bold=True, auto_italic=(c_idx not in no_italic_cols))

    for r_idx, row_data in enumerate(rows):
        row = table.rows[r_idx + 1]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            set_cell_width_dxa(cell, cm_to_dxa(col_widths_cm[c_idx]))
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            set_cell_shading(cell, bg)
            set_cell_margins(cell, top=pad_y, bottom=pad_y, left=pad_x, right=pad_x)
            p = cell.paragraphs[0]
            if c_idx in center_cols or (c_idx == 0 and len(val) <= 6):
                align = WD_ALIGN_PARAGRAPH.CENTER
            else:
                align = WD_ALIGN_PARAGRAPH.LEFT
            style_paragraph(p, align=align, line_spacing=1.15, space_before=0, space_after=0)
            add_formatted_runs(
                p,
                val,
                size=font_size,
                base_bold=False,
                auto_italic=(c_idx not in no_italic_cols),
            )

    p_spacer = doc.add_paragraph()
    style_paragraph(p_spacer, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_before=0, space_after=4)


def add_listing_block(doc, title_text, lines):
    p_title = doc.add_paragraph()
    style_paragraph(
        p_title,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        line_spacing=1.5,
        space_before=8,
        space_after=4,
        keep_with_next=True,
    )
    add_formatted_runs(p_title, title_text, size=12, base_bold=True, auto_italic=True)

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    enforce_fixed_table_widths(tbl, [14.0])
    set_table_borders(tbl, color="CBD5E1")
    cell = tbl.rows[0].cells[0]
    set_cell_width_dxa(cell, cm_to_dxa(14.0))
    set_cell_shading(cell, "F8FAFC")
    set_cell_margins(cell, top=110, bottom=110, left=140, right=140)
    cell.paragraphs[0]._element.getparent().remove(cell.paragraphs[0]._element)

    for ln in lines:
        p = cell.add_paragraph()
        style_paragraph(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.0, space_before=0, space_after=1)
        r = p.add_run(ln)
        set_run_font(r, size=10, bold=False, italic=False)

    p_sp = doc.add_paragraph()
    style_paragraph(p_sp, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_before=0, space_after=4)


# Helper to extract paragraph text cleaned
def ptxt(idx):
    return clean_text(orig.paragraphs[idx].text)


def pjoin(*idxs):
    return clean_text(" ".join(orig.paragraphs[i].text.strip() for i in idxs if orig.paragraphs[i].text.strip()))


def img_path_of(num):
    return os.path.join("scratch_docx_media", "word", "media", f"image{num}.jpeg")


def main():
    doc = Document()

    # Configure Section 0 per Panduan PDF (A4, Margin 4-4-3-3 cm, Page numbers)
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(4.0)
    sec.left_margin = Cm(4.0)
    sec.right_margin = Cm(3.0)
    sec.bottom_margin = Cm(3.0)
    sec.header_distance = Cm(1.5)
    sec.footer_distance = Cm(1.5)
    sec.different_first_page_header_footer = True

    # Normal style defaults
    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Times New Roman"
    normal_style.font.size = Pt(12)

    # First page footer: centered Arabic page number
    fp_footer = sec.first_page_footer.paragraphs[0]
    style_paragraph(fp_footer, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.0, space_before=0, space_after=0)
    r_fp = fp_footer.add_run()
    set_run_font(r_fp, size=12)
    add_page_number_field(r_fp)

    # Subsequent pages header: right-aligned Arabic page number
    hdr_p = sec.header.paragraphs[0]
    style_paragraph(hdr_p, align=WD_ALIGN_PARAGRAPH.RIGHT, line_spacing=1.0, space_before=0, space_after=0)
    r_hdr = hdr_p.add_run()
    set_run_font(r_hdr, size=12)
    add_page_number_field(r_hdr)

    # ==========================================================
    # BAB III PEMBAHASAN (PDF hlm. 9 & 27)
    # ==========================================================
    add_para(doc, "BAB III", align=WD_ALIGN_PARAGRAPH.CENTER, size=12, bold=True, space_before=0, space_after=2, auto_italic=False)
    add_para(doc, "PEMBAHASAN", align=WD_ALIGN_PARAGRAPH.CENTER, size=12, bold=True, space_before=0, space_after=12, auto_italic=False)

    # ==========================================================
    # 1. TINJAUAN PUSTAKA
    # ==========================================================
    add_heading_item(doc, "1.", "Tinjauan Pustaka", level=1, space_before=6, space_after=6)
    add_para(
        doc,
        "Tinjauan pustaka memuat landasan teoretis yang digunakan sebagai acuan ilmiah dalam pelaksanaan kerja praktek dan perancangan perangkat lunak Aquos Platinum di PT. Sharp Electronics Indonesia. Teori utama yang mendasari pengembangan sistem ini mencakup pemodelan sistem berorientasi objek dengan Unified Modeling Language (UML), prinsip normalisasi basis data relasional, arsitektur Progressive Web App (PWA), serta integrasi Vision-Language Model (VLM) untuk otomatisasi pembacaan dokumen.",
    )

    add_heading_item(doc, "a.", "Unified Modeling Language (UML)", level=2)
    add_para(
        doc,
        "Unified Modeling Language (UML) merupakan bahasa pemodelan standar industri untuk memvisualisasikan, merancang, dan mendokumentasikan artefak sistem perangkat lunak berorientasi objek. Mengacu pada standar UML 2.5, diagram yang digunakan dalam perancangan sistem Aquos Platinum meliputi:",
    )
    add_list_item(
        doc,
        "1)",
        "Memodelkan alur kerja (workflow) proses bisnis dari satu aktivitas ke aktivitas lainnya, baik pada sistem manual yang sedang berjalan (As-Is) maupun sistem usulan berbasis digital (To-Be).",
        level=3,
        bold_lead="Activity Diagram: ",
    )
    add_list_item(
        doc,
        "2)",
        "Menggambarkan fungsionalitas sistem dari sudut pandang pengguna (aktor), batasan sistem, serta interaksi antara Admin Service Center dan Teknisi Lapangan terhadap fitur aplikasi.",
        level=3,
        bold_lead="Use Case Diagram: ",
    )
    add_list_item(
        doc,
        "3)",
        "Menggambarkan interaksi dinamis antar-komponen sistem yang tersusun berdasarkan urutan kronologis pesan.",
        level=3,
        bold_lead="Sequence Diagram: ",
    )

    add_heading_item(doc, "b.", "Basis Data Relasional dan Normalisasi", level=2)
    add_para(
        doc,
        "Basis data relasional mengorganisasikan data ke dalam tabel-tabel dua dimensi yang terdiri atas baris (rekaman) dan kolom (atribut). Teori normalisasi basis data yang digagas oleh E.F. Codd serta dikembangkan oleh Connolly & Begg dan Fathansyah merupakan teknik terstruktur untuk menganalisis ketergantungan fungsional (functional dependency). Tujuan utama normalisasi adalah meminimalkan redundansi data dan mencegah anomali modifikasi (insert anomaly, update anomaly, dan delete anomaly) dengan memecah relasi hingga memenuhi Bentuk Normal Ketiga (3NF).",
    )

    add_heading_item(doc, "c.", "Progressive Web App (PWA) dan Vision-Language Model (VLM)", level=2)
    add_para(
        doc,
        "Sistem Aquos Platinum dirancang menggunakan arsitektur Progressive Web App (PWA) berbasis Laravel 13, Inertia.js v3, dan React TypeScript (React 19). PWA memungkinkan aplikasi web diakses melalui perangkat mobile dengan tampilan responsif dan dapat diinstal langsung pada perangkat tanpa bergantung pada distribusi toko aplikasi. Selain itu, sistem mengintegrasikan Vision-Language Model (VLM) dengan dukungan fallback Optical Character Recognition (OCR) lokal untuk mengekstrak teks cetak maupun tulisan tangan pada formulir Surat Perintah Kerja (SPK) Sharp menjadi data terstruktur JSON secara otomatis, sehingga mempercepat proses input data secara signifikan.",
    )

    # ==========================================================
    # 2. PROSEDUR KERJA PRAKTEK
    # ==========================================================
    add_heading_item(doc, "2.", "Prosedur Kerja Praktek", level=1, space_before=12, space_after=6)
    add_para(
        doc,
        "Prosedur kerja praktek menjabarkan tahapan sistematis yang dilaksanakan selama kegiatan di PT. Sharp Electronics Indonesia. Tahapan tersebut mencakup analisis alur pencatatan servis manual, perancangan sistem (System Design), serta perancangan alur logika perangkat lunak (Flowchart) aplikasi Aquos Platinum.",
    )

    # 2a. Perancangan Sistem
    add_heading_item(doc, "a.", "Perancangan Sistem", level=2)
    add_para(
        doc,
        "Perancangan sistem menjabarkan transformasi proses bisnis dan pemodelan teknis aplikasi Aquos Platinum, meliputi Activity Diagram sistem berjalan, Activity Diagram sistem usulan, Use Case Diagram beserta spesifikasinya, Normalisasi Basis Data, Entity-Relationship Diagram (ERD), Relasi Tabel, serta Sequence Diagram.",
    )

    # 2a.1) Activity Diagram Sistem Berjalan
    add_heading_item(doc, "1)", "Activity Diagram Sistem Berjalan", level=3)
    add_para(
        doc,
        "Proses penanganan Surat Perintah Kerja (SPK) yang berjalan saat ini di PT. Sharp Electronics Indonesia masih bertumpu pada formulir kertas fisik rangkap tiga. Alur kerjanya melibatkan tiga pihak utama, yaitu Pelanggan (Customer), Admin Service Center, dan Teknisi Lapangan, sebagaimana dipetakan pada Gambar 3.1.",
    )
    add_image_with_caption(
        doc,
        "activity_diagram_sistem_berjalan_aquos.png",
        "Gambar 3.1 Activity Diagram Sistem Berjalan (Manual SPK)",
        max_width_cm=13.5,
        max_height_cm=16.5,
    )
    add_para(doc, "Rincian alur aktivitas pada sistem berjalan berlangsung sebagai berikut:", space_after=4)
    berjalan_steps = [
        ("a)", "Pelanggan menyampaikan keluhan kerusakan unit elektronik Sharp beserta data kontak dan alamat kepada Admin Service Center, baik melalui telepon maupun datang langsung ke kantor cabang."),
        ("b)", "Admin menerima keluhan tersebut, lalu mencatat detail pelanggan, spesifikasi unit, cabang Mainwork Center, keluhan, serta jadwal target pengerjaan ke formulir SPK kertas rangkap tiga."),
        ("c)", "Admin meletakkan berkas SPK fisik ke buku atau baki tugas harian teknisi."),
        ("d)", "Teknisi Lapangan mengambil berkas SPK dari baki tugas dan menyusun rute perjalanan kunjungan secara manual berdasarkan sebaran lokasi pelanggan."),
        ("e)", "Teknisi mendatangi alamat pelanggan, memeriksa kondisi fisik unit elektronik Sharp, dan mendiagnosis kerusakan perangkat."),
        ("f)", "Teknisi melakukan perbaikan unit, mencatat tindakan serta pergantian suku cadang pada kertas SPK, lalu meminta tanda tangan basah pelanggan sebagai bukti penyelesaian pekerjaan."),
        ("g)", "Setelah kunjungan selesai, teknisi membawa kembali berkas SPK bertanda tangan ke kantor service center."),
        ("h)", "Admin menerima berkas SPK fisik tersebut dan mengetik ulang seluruh data pengerjaan ke spreadsheet (Microsoft Excel) atau buku rekap untuk kebutuhan arsip dan pelaporan."),
    ]
    for m, txt in berjalan_steps:
        add_list_item(doc, m, txt, level=4)

    add_para(doc, "Berdasarkan alur operasional di atas, kendala utama pada sistem berjalan dirangkum pada Tabel 3.1.", space_before=4, space_after=4)
    add_styled_table(
        doc,
        "Tabel 3.1 Analisis Kelemahan pada Sistem Berjalan",
        ["No", "Aspek Operasional", "Permasalahan Sistem Berjalan", "Dampak bagi Perusahaan"],
        [
            ["1", "Media Dokumentasi", "Formulir kertas rangkap tiga mudah sobek, basah, terselip selama mobilitas teknisi, atau tulisannya sulit terbaca.", "Arsip bukti penanganan servis pelanggan berisiko hilang atau rusak."],
            ["2", "Pencatatan Data", "Terjadi penulisan berulang: data dicatat manual di kertas oleh admin dan teknisi, lalu diketik ulang ke spreadsheet.", "Menyita waktu kerja dan rawan salah ketik (human error)."],
            ["3", "Pemantauan Progres", "Admin belum dapat memantau perkembangan pengerjaan unit selama teknisi berada di lapangan.", "Informasi status layanan kepada pelanggan menjadi lambat."],
            ["4", "Bukti Visual Kondisi Unit", "Bukti penyelesaian hanya mengandalkan tanda tangan basah di kertas tanpa foto kondisi unit sebelum dan sesudah servis.", "Verifikasi kondisi fisik unit serta penelusuran audit klaim garansi menjadi lebih sulit."],
        ],
        col_widths_cm=[1.0, 3.1, 5.5, 4.4],
        font_size=10,
        center_cols={0},
    )

    # 2a.2) Activity Diagram Sistem Usulan
    add_heading_item(doc, "2)", "Activity Diagram Sistem Usulan", level=3)
    add_para(
        doc,
        "Sistem usulan Aquos Platinum dirancang sebagai platform pelaporan teknis dan work order digital berbasis Progressive Web App (PWA) yang terintegrasi dengan AI Vision serta Optical Character Recognition (OCR). Karena Admin dan Teknisi menjalankan alur pelaporan teknis yang sama (perbedaan hak akses hanya pada menu Kelola Pengguna khusus Admin), aktivitas usulan dimodelkan dalam dua swimlane utama—Pengguna (Admin / Teknisi) dan Sistem Aquos Platinum—sebagaimana ditampilkan pada Gambar 3.2.",
    )
    add_image_with_caption(
        doc,
        "activity_diagram_sistem_usulan_aquos.png",
        "Gambar 3.2 Activity Diagram Sistem Usulan (Aquos Platinum)",
        max_width_cm=13.5,
        max_height_cm=17.0,
    )
    add_para(doc, "Rincian alur pelaporan teknis pada sistem usulan berlangsung sebagai berikut:", space_after=4)
    usulan_steps = [
        ("a)", "Pengguna (Admin atau Teknisi) masuk (login) ke aplikasi web Aquos Platinum menggunakan alamat email dan kata sandi atau melalui passkey."),
        ("b)", "Sistem memverifikasi kredensial pengguna dan menampilkan Dashboard utama. Khusus pengguna dengan peran Admin, menu Kelola Pengguna otomatis tersedia pada bilah navigasi."),
        ("c)", "Pada Dashboard, pengguna memilih jenis aktivitas pelaporan yang diperlukan: membuat laporan tiket baru melalui formulir Tambah Notif atau melengkapi tiket yang masih berstatus Belum Selesai."),
        ("d)", "Untuk laporan baru, pengguna dapat memilih metode Scan SPK atau input manual. Jika memilih Scan SPK, sistem mengompresi foto dokumen terlebih dahulu, mengekstrak teks melalui AI Vision (Groq atau Gemini) saat perangkat online—atau beralih otomatis (fallback) ke OCR lokal (Tesseract.js) bila perangkat offline atau layanan AI mengalami kendala—lalu mengisi kolom formulir secara otomatis (auto-fill)."),
        ("e)", "Untuk pelaporan lanjutan atas tiket aktif, pengguna memilih tiket berstatus Belum Selesai di Dashboard (dengan filter cabang, status, jenis pekerjaan, bulan, atau batas waktu) dan dapat membuka halaman Detail Tiket untuk mengakses pintasan telepon/WhatsApp pelanggan serta rute Google Maps sebelum membuka formulir Edit Tiket."),
        ("f)", "Pada formulir pelaporan teknis (baik laporan baru maupun lanjutan), pengguna mengisi atau melengkapi data pelanggan, detail unit (model dan serial number), cabang Mainwork Center (Pulogadung, MOI, atau Lain-lain), status biaya (Berbayar atau Tidak Berbayar beserta catatan Garansi/Free Service), jenis pengerjaan (work_types), jam mulai dan selesai, catatan diagnosis teknis, unggahan Foto Kunjungan dan Foto Selesai, serta menentukan status pengerjaan (Belum Selesai atau Selesai), lalu menyimpan data."),
        ("g)", "Sistem mengompresi foto dokumentasi langsung di peramban menggunakan HTML5 Canvas sebelum mengunggahnya ke media penyimpanan (storage publik atau Cloud Storage S3), memvalidasi dan menyimpan atau memperbarui rekaman laporan ke basis data PostgreSQL, serta menyegarkan statistik Dashboard secara real-time."),
        ("h)", "Pengguna memantau status pelaporan teknis dan kelengkapan foto melalui Dashboard, serta dapat mengunduh rekapitulasi laporan dalam format CSV yang kompatibel dengan Microsoft Excel kapan pun dibutuhkan."),
    ]
    for m, txt in usulan_steps:
        add_list_item(doc, m, txt, level=4)

    add_para(doc, "Perbandingan menyeluruh antara sistem berjalan dan sistem usulan dirangkum pada Tabel 3.2.", space_before=4, space_after=4)
    add_styled_table(
        doc,
        "Tabel 3.2 Perbandingan Sistem Berjalan dan Sistem Usulan (Aquos Platinum)",
        ["No", "Parameter Evaluasi", "Sistem Berjalan (Manual SPK)", "Sistem Usulan (Aquos Platinum)"],
        [
            ["1", "Media Pencatatan", "Kertas formulir fisik manual rangkap tiga.", "Aplikasi web PWA terpusat di basis data PostgreSQL."],
            ["2", "Metode Input Pelaporan", "Ditulis manual dengan pena lalu diketik ulang ke Excel.", "Formulir pelaporan digital dengan ekstraksi foto SPK via AI Vision (Groq/Gemini) dan fallback OCR lokal."],
            ["3", "Pemantauan Status", "Menunggu teknisi kembali membawa berkas SPK ke kantor.", "Status Belum Selesai dan Selesai terpantau real-time di Dashboard."],
            ["4", "Dokumentasi Bukti Servis", "Tanda tangan basah di kertas tanpa arsip foto kondisi unit.", "Foto kunjungan dan foto selesai terkompresi HTML5 Canvas di storage / Cloud Storage S3."],
            ["5", "Penyusunan Rekapitulasi", "Merekap manual satu per satu dari tumpukan berkas fisik.", "Ekspor instan rekapitulasi tiket ke format CSV yang kompatibel dengan Microsoft Excel."],
        ],
        col_widths_cm=[1.0, 3.2, 4.5, 5.3],
        font_size=10,
        center_cols={0},
    )

    # 2a.3) Use Case Diagram
    add_heading_item(doc, "3)", "Use Case Diagram dan Spesifikasi Use Case", level=3)
    add_para(
        doc,
        "Use Case Diagram menggambarkan batasan fungsional sistem Aquos Platinum dan interaksi pengguna dengan fitur aplikasi. Sistem memiliki dua peran pengguna berbasis Role-Based Access Control (RBAC), yaitu Admin dan Teknisi, dengan cakupan hak akses operasional yang sama pada seluruh alur pelaporan teknis dan pembeda khusus pada manajemen pengguna:",
    )
    add_list_item(doc, "a)", "Memiliki akses penuh terhadap seluruh operasional pelaporan teknis (autentikasi, pengelolaan tiket dan pindai SPK AI/OCR, unggah foto bukti, detail tiket, pemantauan Dashboard, ekspor CSV, serta pengaturan profil) ditambah hak akses khusus untuk mengelola akun pengguna (Kelola User).", level=4, bold_lead="Admin: ")
    add_list_item(doc, "b)", "Memiliki hak akses yang sama pada seluruh operasional pelaporan teknis di lapangan maupun melalui perangkat mobile PWA, tanpa akses ke modul Kelola Pengguna.", level=4, bold_lead="Teknisi: ")
    add_image_with_caption(
        doc,
        "use_case_diagram_aquos.png",
        "Gambar 3.3 Use Case Diagram Sistem Pelaporan Teknis Aquos Platinum PT. Sharp Electronics Indonesia",
        max_width_cm=13.5,
    )
    add_styled_table(
        doc,
        "Tabel 3.3 Daftar dan Spesifikasi Kebutuhan Fungsional Use Case (UC-01 s.d. UC-09)",
        ["Kode", "Nama Use Case", "Aktor Utama", "Deskripsi Fungsionalitas"],
        [
            ["UC-01", "Autentikasi Pengguna (Login & Logout)", "Admin, Teknisi", "Melakukan login menggunakan email dan kata sandi, passkey, atau Two-Factor Authentication (2FA) serta mengakhiri sesi (logout)."],
            ["UC-02", "Mengelola Tiket & Pelaporan Teknis", "Admin, Teknisi", "Membuat dan memperbarui data tiket servis serta laporan teknis (data pelanggan, unit, Mainwork Center, jadwal, status biaya, jenis pengerjaan, jam mulai–selesai, catatan teknis, dan status pengerjaan)."],
            ["UC-03", "Pindai Dokumen SPK (AI Vision / OCR)", "Admin, Teknisi", "Memperluas (<<extend>>) pengisian formulir tiket dengan memindai foto SPK melalui kamera/galeri menggunakan AI Vision (Groq/Gemini) dan fallback OCR lokal (Tesseract.js) untuk auto-fill data."],
            ["UC-04", "Unggah Foto Kunjungan & Selesai", "Admin, Teknisi", "Mengambil atau mengunggah foto kondisi awal (visit_photo) dan foto selesai (completion_photo) yang otomatis dikompresi via HTML5 Canvas sebelum disimpan ke storage / S3."],
            ["UC-05", "Melihat Detail Tiket & Navigasi Pelanggan", "Admin, Teknisi", "Menampilkan rincian lengkap tiket beserta pintasan langsung telepon/WhatsApp pelanggan dan rute alamat melalui Google Maps."],
            ["UC-06", "Memantau Dashboard, Filter & Status", "Admin, Teknisi", "Memantau ringkasan statistik tiket, menyaring daftar berdasarkan cabang, status, jenis pekerjaan, bulan, dan urutan, serta mengubah status Belum Selesai / Selesai (toggle)."],
            ["UC-07", "Mengekspor Rekapitulasi Laporan (CSV)", "Admin, Teknisi", "Mengunduh data rekapitulasi tiket hasil filter dari Dashboard ke dalam berkas CSV yang kompatibel dengan Microsoft Excel."],
            ["UC-08", "Mengelola Profil & Keamanan Akun", "Admin, Teknisi", "Memperbarui nama, foto profil (avatar), kata sandi, 2FA, serta passkey akun masing-masing."],
            ["UC-09", "Mengelola Akun Pengguna (Kelola User)", "Admin", "Hak akses khusus Admin untuk menambah, mengubah, mencari, menyaring peran, dan menghapus akun pengguna (Admin maupun Teknisi)."],
        ],
        col_widths_cm=[1.4, 3.5, 2.3, 6.8],
        font_size=10,
        no_italic_cols={0},
        center_cols={0},
    )

    # 2a.4) Normalisasi Basis Data
    add_heading_item(doc, "4)", "Normalisasi Basis Data Sistem Aquos Platinum", level=3)
    add_para(
        doc,
        "Normalisasi basis data merupakan proses analisis ketergantungan fungsional (functional dependency) antar-atribut untuk merancang struktur relasi yang bebas dari anomali penyisipan (insert anomaly), pembaruan (update anomaly), dan penghapusan (delete anomaly), sekaligus meminimalkan redundansi data. Perancangan normalisasi pada sistem Aquos Platinum bertitik tolak dari dokumen sumber operasional di lapangan, yaitu formulir Surat Perintah Kerja (SPK) PT. Sharp Electronics Indonesia.",
    )

    add_heading_item(doc, "a)", "Identifikasi Kelompok Data Dokumen Sumber (SPK Sharp)", level=4)
    add_para(doc, "Secara keseluruhan, data pada lembar fisik SPK Sharp dan kebutuhan pencatatan pelaporan teknis terbagi menjadi lima kelompok data utama:", space_after=4)
    spk_groups = [
        ("(1)", "Header SPK: ", "Nomor Notifikasi SPK (No_Notif) dan Cabang Mainwork Center (Pulogadung, MOI, atau Lain-lain)."),
        ("(2)", "Data Pelanggan: ", "Nama lengkap pelanggan, nomor telepon atau WhatsApp, serta alamat lengkap lokasi kunjungan."),
        ("(3)", "Spesifikasi Unit Sharp: ", "Model atau tipe unit perangkat (misalnya AC Inverter 1.5 PK, Smart TV 55 Inch, atau Kulkas) dan nomor seri fisik (Serial Number)."),
        ("(4)", "Detail Pengerjaan Servis: ", "Tanggal servis, batas waktu (deadline), status pembayaran (Berbayar atau Tidak Berbayar), keterangan bebas biaya (Garansi atau Free Service), status pengerjaan (Belum Selesai atau Selesai), daftar tindakan atau jenis pekerjaan (Install Standart, Install Bracket, Penjelasan, Service Minor, Service Mayor, Penambahan, atau Lain-lain), jam mulai dan selesai, serta catatan diagnosis teknis."),
        ("(5)", "Dokumentasi dan Petugas Pencatat: ", "Foto kondisi awal saat kunjungan (visit), foto hasil akhir setelah perbaikan (completion), serta identitas akun petugas pencatat tiket (ID petugas, nama, alamat email, foto profil, dan peran akun)."),
    ]
    for m, lead, body in spk_groups:
        add_list_item(doc, m, body, level=4, bold_lead=lead)

    add_heading_item(doc, "b)", "Bentuk Tidak Normal (Unnormalized Form / UNF)", level=4)
    add_para(
        doc,
        "Pada tahap awal, seluruh atribut mentah dari formulir fisik SPK Sharp dikumpulkan apa adanya ke dalam satu struktur tunggal tanpa aturan relasional. Kondisi ini masih mengandung kelompok atribut berulang (repeating groups) pada daftar jenis pekerjaan dan foto dokumentasi, serta mencampurkan atribut identitas petugas pada setiap rekaman transaksi tiket.",
    )
    add_para(
        doc,
        "Notasi Relasional UNF: SPK_UNF = (No_Notif, Cabang, Nama_Pelanggan, Telp_Pelanggan, Alamat_Pelanggan, Model_Unit, Serial_Number, Tgl_Servis, Deadline, Status_Biaya, Ket_Status, Status_Kerja, {Jenis_Pekerjaan}, Jam_Mulai, Jam_Selesai, {Foto_Servis}, Catatan, ID_Petugas, Nama_Petugas, Email_Petugas, Peran, Avatar)",
        left_indent_cm=2.4,
    )
    add_styled_table(
        doc,
        "Tabel 3.4 Sampel Data Bentuk Tidak Normal (UNF)",
        ["No_Notif", "Nama Pelanggan", "Model Unit", "Status Biaya", "{Jenis_Pekerjaan} (Repeating)", "{Foto_Servis} (Repeating)", "Petugas Pencatat"],
        [
            ["NTF-2026-0901", "Budi Santoso", "AC Inverter 1.5 PK", "tidak_berbayar\n(Garansi)", "1. Service Mayor\n2. Penjelasan", "1. visit_01.jpg\n2. comp_01.jpg", "ID 2: Ahmad Fauzi\n(teknisi)"],
            ["NTF-2026-0902", "Siti Aminah", "Smart TV 55 Inch", "berbayar\n(-)", "1. Service Minor\n2. Install Bracket", "1. visit_02.jpg\n2. comp_02.jpg", "ID 2: Ahmad Fauzi\n(teknisi)"],
        ],
        col_widths_cm=[2.3, 1.9, 1.9, 1.8, 2.2, 2.0, 1.9],
        font_size=8.5,
        no_italic_cols={0, 4, 5},
    )
    add_para(doc, "Catatan: Tabel 3.4 menampilkan tujuh atribut perwakilan dari notasi SPK_UNF agar tampilan tetap ringkas dan terbaca jelas.", space_after=4)
    add_para(doc, "Kelemahan yang ditemukan pada kondisi UNF tersebut meliputi:", space_after=2)
    unf_issues = [
        ("(1)", "Nilai Non-Atomik (Repeating Groups): ", "Satu sel pada kolom Jenis_Pekerjaan dan Foto_Servis memuat lebih dari satu nilai sekaligus, sehingga menyulitkan pengurutan, pencarian spesifik, maupun agregasi data berbasis SQL."),
        ("(2)", "Redundansi dan Anomali Pembaruan (Update Anomaly): ", "Data profil petugas dicatat berulang kali pada setiap tiket servis. Jika petugas mengubah nama atau alamat email, pembaruan harus dilakukan di banyak baris sekaligus agar data tetap konsisten."),
        ("(3)", "Anomali Penyisipan dan Penghapusan (Insert & Delete Anomaly): ", "Data petugas baru tidak dapat disimpan sebelum menangani tiket, dan penghapusan suatu tiket berisiko menghilangkan satu-satunya salinan informasi akun petugas terkait."),
    ]
    for m, lead, body in unf_issues:
        add_list_item(doc, m, body, level=4, bold_lead=lead)

    add_heading_item(doc, "c)", "Bentuk Normal Pertama (1NF - First Normal Form)", level=4)
    add_para(
        doc,
        "Suatu relasi memenuhi Bentuk Normal Pertama (1NF) apabila seluruh atributnya bernilai atomik (skalar tunggal) dan tidak lagi mengandung kelompok berulang (repeating groups). Untuk mengubah SPK_UNF ke bentuk 1NF secara konseptual sesuai kaidah relasional E.F. Codd, diterapkan dua penyesuaian:",
        space_after=4,
    )
    add_list_item(doc, "(1)", "Memisahkan atribut {Foto_Servis} menjadi dua kolom atomik yang berbeda peran secara semantik, yaitu visit_photo (foto kondisi awal kedatangan) dan completion_photo (foto hasil akhir perbaikan).", level=4, bold_lead="Pemecahan Atribut Foto: ")
    add_list_item(doc, "(2)", "Menghilangkan kelompok berulang {Jenis_Pekerjaan} dengan menjabarkan setiap tindakan servis menjadi baris terpisah yang bernilai skalar tunggal pada atribut jenis_pekerjaan. Akibatnya, satu nomor notifikasi (notif_number) dapat muncul pada lebih dari satu baris, sehingga Primary Key tidak dapat lagi hanya mengandalkan notif_number melainkan membentuk Composite Primary Key (notif_number, jenis_pekerjaan).", level=4, bold_lead="Pendataran Kelompok Pekerjaan & Penentuan Kunci Komposit: ")
    add_para(
        doc,
        "Notasi Relasional 1NF: TIKET_SERVIS_1NF = (notif_number [PK], jenis_pekerjaan [PK], mainwork_center, customer_name, customer_phone, customer_address, unit_model, serial_number, service_date, deadline, status, status_note, work_status, start_time, finish_time, visit_photo, completion_photo, notes, user_id, user_name, user_email, user_role, user_avatar)",
        left_indent_cm=2.4,
    )
    add_styled_table(
        doc,
        "Tabel 3.5 Sampel Data Bentuk Normal Pertama (1NF) dengan Composite Key (notif_number, jenis_pekerjaan)",
        ["notif_number (PK)", "jenis_pekerjaan (PK)", "customer_name", "unit_model", "status", "work_status", "user_name"],
        [
            ["NTF-2026-0901", "Service Mayor", "Budi Santoso", "AC Inverter 1.5 PK", "tidak_berbayar", "selesai", "Ahmad Fauzi (teknisi)"],
            ["NTF-2026-0901", "Penjelasan", "Budi Santoso", "AC Inverter 1.5 PK", "tidak_berbayar", "selesai", "Ahmad Fauzi (teknisi)"],
            ["NTF-2026-0902", "Service Minor", "Siti Aminah", "Smart TV 55 Inch", "berbayar", "belum_selesai", "Ahmad Fauzi (teknisi)"],
            ["NTF-2026-0902", "Install Bracket", "Siti Aminah", "Smart TV 55 Inch", "berbayar", "belum_selesai", "Ahmad Fauzi (teknisi)"],
        ],
        col_widths_cm=[2.3, 2.2, 1.8, 1.9, 1.8, 1.9, 2.1],
        font_size=8.5,
        no_italic_cols={0, 1, 4, 5},
    )
    add_para(doc, "Meskipun seluruh atribut pada Tabel 3.5 sudah bernilai atomik, skema 1NF ini masih menyisakan dua masalah serius yang harus diselesaikan pada tahap berikutnya:", space_after=2)
    add_list_item(doc, "(1)", "Atribut identitas tiket seperti customer_name, unit_model, status, dan work_status tercatat berulang pada setiap baris tindakan pekerjaan yang berbeda untuk tiket yang sama.", level=4, bold_lead="Ketergantungan Parsial: ")
    add_list_item(doc, "(2)", "Atribut profil petugas (user_name, user_email, user_role, user_avatar) masih menempel pada setiap baris tiket.", level=4, bold_lead="Ketergantungan Transitif: ")

    add_heading_item(doc, "d)", "Bentuk Normal Kedua (2NF - Second Normal Form)", level=4)
    add_para(
        doc,
        "Relasi 1NF dinyatakan memenuhi Bentuk Normal Kedua (2NF) apabila sudah terbebas dari ketergantungan fungsional parsial (Partial Functional Dependency), artinya setiap atribut non-kunci harus bergantung penuh pada keseluruhan atribut pembentuk Composite Primary Key (notif_number, jenis_pekerjaan), bukan hanya pada salah satu bagiannya saja.",
        space_after=4,
    )
    add_list_item(doc, "(1)", "notif_number -> mainwork_center, customer_name, customer_phone, customer_address, unit_model, serial_number, service_date, deadline, status, status_note, work_status, start_time, finish_time, visit_photo, completion_photo, notes, user_id, user_name, user_email, user_role, user_avatar. Seluruh atribut tersebut hanya bergantung pada notif_number dan tidak bergantung pada jenis_pekerjaan.", level=4, bold_lead="Identifikasi Ketergantungan Parsial: ")
    add_list_item(doc, "(2)", "(notif_number, jenis_pekerjaan) -> entitas rincian tindakan servis yang dilakukan pada tiket terkait.", level=4, bold_lead="Identifikasi Ketergantungan Penuh: ")
    add_para(doc, "Untuk menghilangkan ketergantungan parsial tersebut, relasi 1NF dipecah menjadi dua relasi 2NF berikut:", space_after=2)
    add_para(
        doc,
        "TIKET_SERVIS_2NF = (notif_number [PK], mainwork_center, customer_name, customer_phone, customer_address, unit_model, serial_number, service_date, deadline, status, status_note, work_status, start_time, finish_time, visit_photo, completion_photo, notes, user_id, user_name, user_email, user_role, user_avatar)",
        left_indent_cm=2.4,
        space_after=4,
    )
    add_para(
        doc,
        "DETAIL_PEKERJAAN_2NF = (notif_number [PK, FK], jenis_pekerjaan [PK])",
        left_indent_cm=2.4,
    )
    add_para(
        doc,
        "Kedua relasi di atas telah memenuhi syarat 2NF karena duplikasi data pelanggan dan unit akibat pengulangan jenis pekerjaan telah hilang. Namun, pada TIKET_SERVIS_2NF masih terdapat ketergantungan transitif melalui atribut user_id, sehingga proses normalisasi dilanjutkan ke tahap 3NF.",
    )

    add_heading_item(doc, "e)", "Bentuk Normal Ketiga (3NF - Third Normal Form) dan BCNF", level=4)
    add_para(
        doc,
        "Sebuah relasi memenuhi Bentuk Normal Ketiga (3NF) apabila telah memenuhi 2NF dan tidak memiliki ketergantungan fungsional transitif (Transitive Functional Dependency), yakni kondisi ketika suatu atribut non-kunci bergantung pada atribut non-kunci lainnya, bukan langsung kepada Primary Key.",
        space_after=4,
    )
    add_list_item(doc, "(1)", "Pada TIKET_SERVIS_2NF ditemukan rantai ketergantungan transitif: notif_number -> user_id -> (user_name, user_email, user_role, user_avatar). Informasi profil petugas tidak ditentukan secara langsung oleh nomor notifikasi SPK, melainkan oleh identitas akun pencatat (user_id).", level=4, bold_lead="Identifikasi Ketergantungan Transitif: ")
    add_list_item(doc, "(2)", "Atribut profil petugas dipisahkan ke dalam tabel master tersendiri bernama USERS, sedangkan pada tabel transaksi SERVICE_TICKETS cukup disimpan kunci asing created_by (menggantikan user_id untuk menegaskan peran akun pembuat/pencatat tiket). Dengan demikian diperoleh tiga entitas konseptual berstandar 3NF:", level=4, bold_lead="Dekomposisi ke Tiga Entitas 3NF: ")
    add_para(
        doc,
        "• USERS = (id [PK], name, email, role, avatar)\n• SERVICE_TICKETS = (notif_number [PK], created_by [FK], mainwork_center, customer_name, customer_phone, customer_address, unit_model, serial_number, service_date, deadline, status, status_note, work_status, start_time, finish_time, visit_photo, completion_photo, notes)\n• DETAIL_PEKERJAAN = (notif_number [PK, FK], jenis_pekerjaan [PK])",
        left_indent_cm=2.4,
        space_after=4,
    )
    add_list_item(doc, "(3)", "Pada ketiga entitas hasil dekomposisi di atas, setiap determinan (id dan email pada USERS, notif_number pada SERVICE_TICKETS, serta kombinasi (notif_number, jenis_pekerjaan) pada DETAIL_PEKERJAAN) seluruhnya berstatus sebagai Candidate Key. Oleh karena itu, struktur konseptual ini tidak hanya memenuhi 3NF, tetapi sekaligus memenuhi standar Boyce-Codd Normal Form (BCNF).", level=4, bold_lead="Validasi Boyce-Codd Normal Form (BCNF): ")

    add_styled_table(
        doc,
        "Tabel 3.6 Entitas USERS Hasil Dekomposisi 3NF",
        ["id (PK)", "name", "email", "role", "avatar"],
        [
            ["1", "Ridhwan Anang", "admin@sharp-aquosplatinum.com", "admin", "avatars/admin.jpg"],
            ["2", "Ahmad Fauzi", "fauzi@sharp-aquosplatinum.com", "teknisi", "avatars/fauzi.jpg"],
        ],
        col_widths_cm=[1.4, 3.2, 4.6, 1.8, 3.0],
        font_size=9.5,
        no_italic_cols={0, 2, 3, 4},
        center_cols={0},
    )
    add_styled_table(
        doc,
        "Tabel 3.7 Entitas SERVICE_TICKETS Hasil Dekomposisi 3NF",
        ["notif_number (PK)", "created_by (FK)", "customer_name", "unit_model", "status", "work_status", "mainwork_center"],
        [
            ["NTF-2026-0901", "2", "Budi Santoso", "AC Inverter 1.5 PK", "tidak_berbayar", "selesai", "Pulogadung"],
            ["NTF-2026-0902", "2", "Siti Aminah", "Smart TV 55 Inch", "berbayar", "belum_selesai", "MOI"],
        ],
        col_widths_cm=[2.3, 2.0, 2.1, 2.1, 1.8, 1.9, 1.8],
        font_size=8.5,
        no_italic_cols={0, 1, 4, 5, 6},
        center_cols={1},
    )
    add_styled_table(
        doc,
        "Tabel 3.8 Entitas DETAIL_PEKERJAAN Hasil Dekomposisi 3NF",
        ["notif_number (PK, FK)", "jenis_pekerjaan (PK)", "Keterangan Relasi"],
        [
            ["NTF-2026-0901", "Service Mayor", "Merujuk SERVICE_TICKETS.notif_number"],
            ["NTF-2026-0901", "Penjelasan", "Merujuk SERVICE_TICKETS.notif_number"],
            ["NTF-2026-0902", "Service Minor", "Merujuk SERVICE_TICKETS.notif_number"],
            ["NTF-2026-0902", "Install Bracket", "Merujuk SERVICE_TICKETS.notif_number"],
        ],
        col_widths_cm=[3.8, 3.8, 6.4],
        font_size=9.5,
        no_italic_cols={0, 1},
    )

    add_heading_item(doc, "f)", "Implementasi Skema Fisik pada Basis Data PostgreSQL Aquos Platinum", level=4)
    add_para(
        doc,
        "Pada tahap implementasi fisik menggunakan framework Laravel 13 dan PostgreSQL, rancangan logis 3NF di atas diadaptasi secara pragmatis ke dalam dua tabel fisik utama—yaitu tabel users (13 kolom) dan tabel service_tickets (23 kolom)—dengan penyesuaian teknis berikut:",
        space_after=4,
    )
    impl_points = [
        ("(1)", "Penerapan Surrogate Primary Key (id) dan Natural Unique Key: ", "Pada tabel service_tickets, identifikasi baris internal menggunakan Surrogate Primary Key berupa kolom id bertipe BIGINT (PostgreSQL Identity auto-increment) agar lebih ringkas dan stabil di tingkat pengindeksan B-Tree, sedangkan notif_number dipertahankan sebagai kolom VARCHAR(255) dengan batasan UNIQUE NOT NULL untuk mencegah duplikasi nomor SPK."),
        ("(2)", "Denormalisasi Terkendali dari DETAIL_PEKERJAAN ke Tipe Data JSON (work_types): ", "Pada implementasi PostgreSQL, himpunan tindakan dari tabel konseptual DETAIL_PEKERJAAN dipetakan secara terkendali ke kolom work_types bertipe native JSON NOT NULL serta kolom pendukung other_work_text (VARCHAR(255) NULLABLE) ketika pengguna memilih opsi 'Lain-lain'. Keputusan ini meniadakan kebutuhan operasi JOIN berulang saat memuat daftar tiket di Dashboard maupun saat ekspor rekapitulasi CSV, sekaligus menjaga keutuhan riwayat checklist tindakan pada masing-masing tiket."),
        ("(3)", "Integritas Referensial dengan ON DELETE SET NULL: ", "Kolom created_by (BIGINT NULLABLE) bertindak sebagai Foreign Key menuju users(id) dengan kebijakan ON DELETE SET NULL. Bila suatu akun pengguna dihapus oleh Admin dari menu Kelola Pengguna, seluruh rekaman tiket servis beserta dokumentasinya tetap tersimpan utuh sebagai arsip audit, dan hanya kolom created_by yang otomatis berubah menjadi NULL."),
        ("(4)", "Kelengkapan Kolom Autentikasi dan Audit Framework Laravel 13: ", "Tabel users dilengkapi kolom bawaan keamanan Laravel 13, yakni password (hash Bcrypt), email_verified_at, remember_token, serta tiga kolom Two-Factor Authentication (two_factor_secret, two_factor_recovery_codes, dan two_factor_confirmed_at), selain kolom audit created_at dan updated_at pada kedua tabel."),
        ("(5)", "Standarisasi Domain Nilai dan Validasi Aplikasi: ", "Nilai status pembayaran dibatasi pada domain 'berbayar' dan 'tidak_berbayar' (dengan status_note opsional seperti 'Garansi' atau 'Free Service'), status pengerjaan pada 'belum_selesai' dan 'selesai', serta cabang mainwork_center ('Pulogadung', 'MOI', atau 'Lain-lain'). Alokasi fisik kolom string menggunakan VARCHAR(255), sementara batas panjang masukan ketat seperti notif_number dan customer_phone (maksimal 50 karakter) ditegakkan di lapisan Form Request Validation aplikasi."),
    ]
    for m, lead, body in impl_points:
        add_list_item(doc, m, body, level=4, bold_lead=lead)

    add_styled_table(
        doc,
        "Tabel 3.9 Kamus Kolom Fisik Tabel users (PostgreSQL)",
        ["No", "Nama Kolom", "Tipe Data", "Constraint", "Keterangan"],
        [
            ["1", "id", "BIGINT", "PRIMARY KEY (IDENTITY)", "Identitas unik internal akun pengguna (Surrogate Primary Key)."],
            ["2", "name", "VARCHAR(255)", "NOT NULL", "Nama lengkap pengguna (Admin atau Teknisi)."],
            ["3", "email", "VARCHAR(255)", "UNIQUE, NOT NULL", "Alamat email aktif yang digunakan untuk autentikasi login."],
            ["4", "email_verified_at", "TIMESTAMP", "NULLABLE", "Stempel waktu verifikasi alamat email akun."],
            ["5", "password", "VARCHAR(255)", "NOT NULL", "Kata sandi pengguna terenkripsi menggunakan hash Bcrypt."],
            ["6", "role", "VARCHAR(255)", "NOT NULL, DEFAULT 'teknisi', INDEX", "Peran otorisasi pengguna dalam aplikasi ('admin' atau 'teknisi')."],
            ["7", "avatar", "VARCHAR(255)", "NULLABLE", "Jalur berkas foto profil akun pengguna pada storage."],
            ["8", "remember_token", "VARCHAR(100)", "NULLABLE", "Token sesi persisten fitur Remember Me bawaan Laravel."],
            ["9", "two_factor_secret", "TEXT", "NULLABLE", "Kunci rahasia terenkripsi untuk Two-Factor Authentication (2FA)."],
            ["10", "two_factor_recovery_codes", "TEXT", "NULLABLE", "Kumpulan kode pemulihan darurat 2FA dalam format terenkripsi."],
            ["11", "two_factor_confirmed_at", "TIMESTAMP", "NULLABLE", "Stempel waktu konfirmasi aktivasi 2FA oleh pengguna."],
            ["12", "created_at", "TIMESTAMP", "NULLABLE", "Stempel waktu saat akun pengguna pertama kali dibuat."],
            ["13", "updated_at", "TIMESTAMP", "NULLABLE", "Stempel waktu pembaruan terakhir profil atau kredensial akun."],
        ],
        col_widths_cm=[0.8, 3.5, 2.2, 3.2, 4.3],
        font_size=9.0,
        no_italic_cols={0, 1, 2, 3},
        center_cols={0},
    )

    add_styled_table(
        doc,
        "Tabel 3.10 Kamus Kolom Fisik Tabel service_tickets (PostgreSQL)",
        ["No", "Nama Kolom", "Tipe Data", "Constraint", "Keterangan"],
        [
            ["1", "id", "BIGINT", "PRIMARY KEY (IDENTITY)", "Identitas unik internal transaksi tiket (Surrogate Primary Key)."],
            ["2", "created_by", "BIGINT", "FOREIGN KEY -> users(id), NULLABLE, ON DELETE SET NULL", "ID akun pengguna (Admin/Teknisi) yang mencatat atau membuat tiket."],
            ["3", "notif_number", "VARCHAR(255)", "UNIQUE, NOT NULL", "Nomor notifikasi SPK Sharp sebagai Unique Key (validasi form maks. 50 karakter)."],
            ["4", "customer_name", "VARCHAR(255)", "NOT NULL", "Nama lengkap pelanggan pemilik unit elektronik Sharp."],
            ["5", "customer_phone", "VARCHAR(255)", "NOT NULL, INDEX", "Nomor telepon/WhatsApp pelanggan (validasi form maks. 50 karakter)."],
            ["6", "customer_address", "TEXT", "NULLABLE", "Alamat lengkap lokasi kunjungan perbaikan di lapangan."],
            ["7", "unit_model", "VARCHAR(255)", "NOT NULL", "Model atau tipe produk elektronik Sharp (misalnya AC, TV, Kulkas)."],
            ["8", "serial_number", "VARCHAR(255)", "NOT NULL", "Nomor seri fisik (Serial Number) perangkat elektronik."],
            ["9", "service_date", "DATE", "NULLABLE, INDEX", "Tanggal pelaksanaan perbaikan atau kunjungan unit di lokasi pelanggan."],
            ["10", "deadline", "DATE", "NULLABLE, COMPOSITE INDEX", "Batas waktu target penyelesaian tiket servis (diindeks bersama work_status)."],
            ["11", "status", "VARCHAR(255)", "NOT NULL, INDEX", "Klasifikasi biaya layanan servis ('berbayar' atau 'tidak_berbayar')."],
            ["12", "status_note", "VARCHAR(255)", "NULLABLE", "Keterangan status bebas biaya ('Garansi' atau 'Free Service'); NULL jika berbayar."],
            ["13", "work_status", "VARCHAR(255)", "NOT NULL, DEFAULT 'belum_selesai', INDEX", "Status penyelesaian pekerjaan tiket ('belum_selesai' atau 'selesai')."],
            ["14", "work_types", "JSON", "NOT NULL", "Daftar jenis pekerjaan dalam bentuk array JSON (denormalisasi terkendali dari DETAIL_PEKERJAAN)."],
            ["15", "other_work_text", "VARCHAR(255)", "NULLABLE", "Deskripsi pekerjaan tambahan apabila opsi 'Lain-lain' dipilih pada checklist."],
            ["16", "mainwork_center", "VARCHAR(255)", "NOT NULL, INDEX", "Cabang Mainwork Center penanggung jawab ('Pulogadung', 'MOI', atau 'Lain-lain')."],
            ["17", "start_time", "VARCHAR(255)", "NULLABLE", "Waktu mulai pengerjaan servis di lokasi pelanggan (format hh:mm)."],
            ["18", "finish_time", "VARCHAR(255)", "NULLABLE", "Waktu selesai pengerjaan servis di lokasi pelanggan (format hh:mm)."],
            ["19", "visit_photo", "VARCHAR(255)", "NULLABLE", "Jalur atau URL berkas foto kondisi unit saat kedatangan (storage / S3)."],
            ["20", "completion_photo", "VARCHAR(255)", "NULLABLE", "Jalur atau URL berkas foto kondisi akhir unit setelah selesai diperbaiki."],
            ["21", "notes", "TEXT", "NULLABLE", "Catatan keluhan, diagnosis kerusakan teknis, dan suku cadang yang diganti."],
            ["22", "created_at", "TIMESTAMP", "NULLABLE", "Stempel waktu pencatatan awal rekaman tiket servis ke sistem."],
            ["23", "updated_at", "TIMESTAMP", "NULLABLE", "Stempel waktu pembaruan terakhir data atau status pengerjaan tiket."],
        ],
        col_widths_cm=[0.8, 3.2, 2.2, 3.4, 4.4],
        font_size=9.0,
        no_italic_cols={0, 1, 2, 3},
        center_cols={0},
    )

    add_heading_item(doc, "g)", "Manfaat Penerapan Normalisasi pada Sistem Aquos Platinum", level=4)
    add_para(doc, "Penerapan normalisasi hingga 3NF/BCNF yang dipadukan dengan optimasi skema fisik PostgreSQL memberikan empat manfaat utama bagi keandalan aplikasi:", space_after=4)
    benefits = [
        ("(1)", "Efisiensi Media Penyimpanan: ", "Menghilangkan pengulangan data profil pengguna pada setiap rekaman transaksi tiket karena identitas akun dipusatkan pada tabel master users."),
        ("(2)", "Pencegahan Anomali Modifikasi: ", "Pembaruan nama, email, peran, maupun kata sandi cukup dilakukan satu kali pada tabel users tanpa berisiko merusak konsistensi riwayat tiket."),
        ("(3)", "Perlindungan Arsip Audit Operasional: ", "Relasi Foreign Key created_by dengan kebijakan ON DELETE SET NULL menjaga riwayat transaksi SPK, foto dokumentasi, dan diagnosis teknis tetap aman dari penghapusan berantai."),
        ("(4)", "Keseimbangan Normalisasi dan Performa Kueri: ", "Pemanfaatan Surrogate Primary Key id, Unique Index pada notif_number, serta penyimpanan kolom JSON work_types menghasilkan performa baca yang cepat pada halaman Dashboard dan ekspor laporan."),
    ]
    for m, lead, body in benefits:
        add_list_item(doc, m, body, level=4, bold_lead=lead)

    # 2a.5) ERD
    add_heading_item(doc, "5)", "Entity-Relationship Diagram (ERD)", level=3)
    add_para(doc, ptxt(213))
    add_para(doc, pjoin(214, 217))
    add_image_with_caption(doc, "erd_aquos_clean.png", clean_text(orig.paragraphs[219].text), max_width_cm=13.5)
    add_para(doc, ptxt(221))
    add_heading_item(doc, "a)", "Entitas USERS (Master Entity / Akun Pengguna)", level=4)
    add_para(doc, pjoin(223, 226))
    add_heading_item(doc, "b)", "Entitas SERVICE_TICKETS (Transaction Entity / Nota SPK Servis)", level=4)
    add_para(doc, ptxt(229))
    for idx, m in zip([230, 231, 232, 233, 237], ["(1)", "(2)", "(3)", "(4)", "(5)"]):
        t = pjoin(233, 236) if idx == 233 else ptxt(idx)
        head, body = t.split(":", 1)
        add_list_item(doc, m, body.strip(), level=4, bold_lead=head.strip() + ": ")
    add_heading_item(doc, "c)", "Relasi 'Mencatat / Membuat' dan Kardinalitas (USERS 1 : N SERVICE_TICKETS)", level=4)
    add_para(doc, pjoin(241, 242))
    for idx, m in zip([243, 244, 245], ["(1)", "(2)", "(3)"]):
        t = ptxt(idx).replace("0 .N", "0..N")
        head, body = t.split(":", 1)
        add_list_item(doc, m, body.strip(), level=4, bold_lead=head.strip() + ": ")
    add_heading_item(doc, "d)", "Integritas Referensial dan Aturan Penghapusan Data (ON DELETE SET NULL)", level=4)
    add_para(doc, ptxt(250))
    add_heading_item(doc, "e)", "Independensi Penugasan Operasional Teknisi", level=4)
    add_para(doc, ptxt(253))

    # 2a.6) Relasi Tabel
    add_heading_item(doc, "6)", "Relasi Tabel", level=3)
    add_para(doc, pjoin(256, 259))
    add_para(doc, pjoin(260, 263))
    add_image_with_caption(doc, "relasi_tabel_aquos_clean.png", clean_text(orig.paragraphs[265].text), max_width_cm=13.5)
    add_para(doc, ptxt(267))

    add_heading_item(doc, "a)", "Struktur Skema Fisik Tabel users (Master Akun Pengguna)", level=4)
    add_para(doc, ptxt(269))
    users_cols = [
        ("id (BIGINT IDENTITY): ", pjoin(270, 273).split(":", 1)[1].strip()),
        ("name (VARCHAR(255), NOT NULL): ", ptxt(275)),
        ("email (VARCHAR(255), UNIQUE, NOT NULL): ", ptxt(277).replace("NULL:", "").strip()),
        ("role (VARCHAR(255), NOT NULL, DEFAULT 'teknisi'): ", ptxt(279).replace("'teknisi'):", "").strip()),
        ("avatar (VARCHAR(255), NULLABLE): ", ptxt(281)),
        ("password (VARCHAR(255), NOT NULL): ", ptxt(283)),
        ("Atribut Internal Framework Laravel: ", pjoin(285, 286, 289)),
        ("Timestamps (created_at dan updated_at, TIMESTAMP, NULLABLE): ", ptxt(290).split(":", 1)[1].strip()),
    ]
    for i, (h, b) in enumerate(users_cols, 1):
        add_list_item(doc, f"({i})", b, level=4, bold_lead=h)

    add_heading_item(doc, "b)", "Struktur Skema Fisik Tabel service_tickets (Transaksi Surat Perintah Kerja)", level=4)
    add_para(doc, ptxt(293))
    st_cols = [
        ("id (BIGINT IDENTITY): ", ptxt(294).split(":", 1)[1].strip()),
        ("notif_number (VARCHAR(255), UNIQUE, NOT NULL): ", ptxt(295).split(":", 1)[1].strip()),
        ("created_by (BIGINT, NULLABLE): ", pjoin(296, 297, 300).split(":", 1)[1].strip()),
        ("Data Konsumen & Perangkat: ", pjoin(301, 302).split(":", 1)[1].strip()),
        ("Parameter Layanan & Cabang: ", ptxt(303).split(":", 1)[1].strip()),
        ("Status & Teknis Pengerjaan: ", pjoin(304, 305, 308).split(":", 1)[1].strip()),
        ("Bukti Dokumentasi Fisik: ", pjoin(309, 310).split(":", 1)[1].strip()),
        ("Timestamps: ", ptxt(311).split(":", 1)[1].strip()),
    ]
    for i, (h, b) in enumerate(st_cols, 1):
        add_list_item(doc, f"({i})", b, level=4, bold_lead=h)

    add_heading_item(doc, "c)", "Integritas Referensial dan Aturan Relasi Fisik (created_by -> users.id)", level=4)
    add_para(doc, ptxt(313))
    for i, (idx, m) in enumerate([(314, "(1)"), (318, "(2)"), (319, "(3)"), (320, "(4)")]):
        t = pjoin(314, 317) if idx == 314 else ptxt(idx)
        h, b = t.split(":", 1)
        add_list_item(doc, m, b.strip(), level=4, bold_lead=h.strip() + ": ")

    add_heading_item(doc, "d)", "Struktur dan Strategi Pengindeksan Fisik Basis Data (Database Indexing)", level=4)
    add_para(doc, ptxt(324))
    idx_items = [
        ptxt(325),
        ptxt(326),
        pjoin(327, 328, 331),
        ptxt(332),
    ]
    for i, t in enumerate(idx_items, 1):
        h, b = t.split(":", 1)
        add_list_item(doc, f"({i})", b.strip(), level=4, bold_lead=h.strip() + ": ")

    add_para(doc, ptxt(333).replace("Tabel 3.10", "Tabel 3.11"))
    add_styled_table(
        doc,
        "Tabel 3.11 Matriks Relasi Antar-Tabel dan Integritas Referensial Sistem Aquos Platinum",
        ["No", "Tabel & Kolom Asal (FK)", "Tabel & Kolom Rujukan (PK)", "Kardinalitas", "Aksi Referensial", "Kebijakan Integritas Data"],
        [
            [
                "1",
                "service_tickets.created_by",
                "users.id",
                "Many-to-One (N : 1)\n• service_tickets -> users: 0..1 : 1\n• users -> service_tickets: 0..N",
                "ON DELETE SET NULL",
                "Menghubungkan tiket servis dengan akun pengguna pencatat. Kolom created_by bersifat NULLABLE; jika akun pengguna dihapus, riwayat transaksi tiket, foto bukti, dan catatan perbaikan tetap tersimpan utuh di basis data dengan nilai created_by otomatis diubah menjadi NULL (mencegah cascade delete).",
            ]
        ],
        col_widths_cm=[0.8, 2.6, 2.4, 2.5, 2.0, 3.7],
        font_size=9.0,
        no_italic_cols={0, 1, 2, 4},
        center_cols={0},
    )
    add_para(
        doc,
        "Konfigurasi dan spesifikasi lengkap dari 10 (sepuluh) pengindeksan B-Tree pada basis data PostgreSQL sistem Aquos Platinum dirangkum pada Tabel 3.12.",
    )
    add_styled_table(
        doc,
        "Tabel 3.12 Katalog Pengindeksan Fisik Basis Data PostgreSQL Aquos Platinum",
        ["No", "Nama Indeks Fisik", "Tabel", "Kolom Terindeks", "Kategori Indeks", "Tujuan Optimasi Kueri Operasional"],
        [
            ["1", "users_pkey", "users", "id", "Primary Key (B-Tree)", "Pencarian identitas unik akun instan O(log n) serta penjaminan integritas target referensi foreign key."],
            ["2", "service_tickets_pkey", "service_tickets", "id", "Primary Key (B-Tree)", "Akses baris fisik transaksi tiket servis instan O(log n) pada internal database."],
            ["3", "users_email_unique", "users", "email", "Unique Key (B-Tree)", "Validasi keunikan kredensial login serta pencegahan anomali duplikasi alamat email akun."],
            ["4", "service_tickets_notif_number_\nunique", "service_tickets", "notif_number", "Unique Key (B-Tree)", "Menjamin keunikan nomor fisik SPK Sharp di seluruh sistem dan mempercepat pencarian tiket berbasis nomor notifikasi."],
            ["5", "users_role_index", "users", "role", "Single-Column (B-Tree)", "Mempercepat kueri penyaringan pembagian peran pengguna (daftar akun 'admin' vs 'teknisi')."],
            ["6", "idx_service_tickets_\nservice_date", "service_tickets", "service_date", "Single-Column (B-Tree)", "Mengoptimalkan kueri pemilahan rekapitulasi pelaporan pengerjaan servis harian dan bulanan."],
            ["7", "idx_service_tickets_status", "service_tickets", "status", "Single-Column (B-Tree)", "Penyaringan cepat klasifikasi biaya servis ('berbayar' vs 'tidak_berbayar')."],
            ["8", "idx_service_tickets_\nmainwork_center", "service_tickets", "mainwork_center", "Single-Column (B-Tree)", "Pemisahan kueri beban kerja tiket per cabang service center ('Pulogadung' vs 'MOI')."],
            ["9", "idx_service_tickets_\ncustomer_phone", "service_tickets", "customer_phone", "Single-Column (B-Tree)", "Memfasilitasi pencarian cepat riwayat servis berulang pelanggan berdasarkan nomor telepon konsumen."],
            ["10", "service_tickets_work_status_\ndeadline_index", "service_tickets", "work_status, deadline", "Composite (B-Tree)", "Mempercepat penyaringan tiket berdasarkan work_status dan pengurutan deadline pada Dashboard (WHERE work_status = 'belum_selesai' ORDER BY deadline ASC)."],
        ],
        col_widths_cm=[0.8, 3.6, 2.3, 2.0, 2.0, 3.3],
        font_size=8.5,
        no_italic_cols={0, 1, 2, 3},
        center_cols={0},
    )

    # 2a.7) Sequence Diagram
    add_heading_item(doc, "7)", "Sequence Diagram", level=3)
    add_para(doc, pjoin(350, 353, 354))

    add_heading_item(doc, "a)", "Sequence Diagram Proses Autentikasi Pengguna (Login - UC-01)", level=4)
    add_para(doc, ptxt(357))
    for i, idx in enumerate([358, 359, 361, 362, 363], 1):
        t = ptxt(idx)
        h, b = t.split(":", 1) if t.count(":") == 1 else (t.rsplit(":", 1)[0], t.rsplit(":", 1)[1])
        add_list_item(doc, f"({i})", b.strip(), level=4, bold_lead=h.strip() + ": ")
    add_para(doc, "Rincian urutan aliran pesan:", space_before=4, space_after=2)
    seq1 = [
        ptxt(367),
        ptxt(368),
        ptxt(369),
        ptxt(370),
        pjoin(371, 372),
        pjoin(373, 374),
        ptxt(375),
        ptxt(376),
        ptxt(377),
    ]
    for i, s in enumerate(seq1, 1):
        add_list_item(doc, f"({i})", s, level=4)
    add_para(doc, ptxt(380), space_before=2, space_after=2)
    for idx, m in zip([381, 382, 383, 384], ["(a)", "(b)", "(c)", "(d)"]):
        add_list_item(doc, m, ptxt(idx), level=4)
    add_para(doc, ptxt(385), bold=True, space_before=2, space_after=2)
    for idx, m in zip([386, 387], ["(a)", "(b)"]):
        add_list_item(doc, m, ptxt(idx), level=4)
    add_image_with_caption(doc, "sequence_diagram_login_aquos.png", clean_text(orig.paragraphs[391].text), max_width_cm=13.5)

    add_heading_item(doc, "b)", "Sequence Diagram Pembuatan Tiket, Scan AI VLM, dan Fallback OCR (UC-02, UC-03)", level=4)
    add_para(
        doc,
        "Skenario ini memodelkan interaksi komponen saat Pengguna (Admin atau Teknisi) memindai lembar SPK Sharp pada sistem Aquos Platinum menggunakan AI Vision (Groq atau Gemini) beserta mekanisme fallback OCR lokal (Tesseract.js) sebelum menyimpan tiket ke basis data. Komponen yang berkolaborasi meliputi:",
    )
    seq2_comp = [
        ("Aktor Pengguna (Admin/Teknisi): ", "Staf service center atau teknisi lapangan yang mengoperasikan formulir pembuatan tiket."),
        ("<<boundary>> :ScannerModal: ", "Dialog pemindaian dokumen SPK dan formulir input tiket digital (document-scanner-dialog.tsx dan ticket-form.tsx)."),
        ("<<controller>> :ScanDocController: ", "Pengendali rute POST /tickets/scan-document (ScanDocumentController.php)."),
        ("<<service>> :DocScannerService: ", "Layanan pemindaian melalui kontrak DocumentScannerInterface (GroqDocumentScanner.php dan GeminiDocumentScanner.php)."),
        ("<<external API>> :Groq/Gemini API: ", "Layanan REST API multimodal Vision-Language Model untuk ekstraksi JSON terstruktur."),
        ("<<controller>> :TicketController: ", "Pengendali transaksi tiket servis (ServiceTicketController.php)."),
        ("<<database>> :PostgreSQL: ", "Basis data relasional penyimpanan tabel service_tickets."),
    ]
    for i, (h, b) in enumerate(seq2_comp, 1):
        add_list_item(doc, f"({i})", b, level=4, bold_lead=h)
    add_para(doc, "Rincian urutan aliran pesan:", space_before=4, space_after=2)
    seq2_msgs = [
        "Pengguna memilih berkas gambar atau mengambil foto lembar SPK melalui :ScannerModal.",
        ":ScannerModal mengompresi gambar di peramban menggunakan compressImage() agar ukuran payload optimal.",
        "Kondisi [Online: Ekstraksi AI Vision]: :ScannerModal mengirim permintaan multipart POST /tickets/scan-document ke :ScanDocController.",
        ":ScanDocController memvalidasi berkas (maks. 10 MB) lalu memanggil metode scan($document) pada :DocScannerService.",
        ":DocScannerService mengonversi gambar ke Base64 dan mengirim permintaan ke Groq/Gemini API bersama system prompt terstruktur.",
        "API eksternal mengembalikan teks JSON hasil ekstraksi, lalu :DocScannerService memetakannya ke objek DTO ParsedDocumentData dan mengirimkannya kembali ke :ScannerModal sebagai JsonResponse.",
        "Kondisi [Offline / AI Gagal: Fallback OCR Lokal]: :ScannerModal menjalankan pemindaian Tesseract.js langsung di peramban beserta parseRepairDocument().",
        ":ScannerModal menampilkan pratinjau (review) lalu mengisi kolom :TicketForm secara otomatis (auto-fill).",
        "Pengguna meninjau/mengoreksi isian formulir dan menekan tombol simpan; :TicketForm mengirim permintaan POST /tickets ke :TicketController.",
        ":TicketController menetapkan created_by dan work_status = 'belum_selesai' (bila belum diisi), menyimpan data ke :PostgreSQL, lalu mengarahkan kembali ke /dashboard dengan pesan sukses.",
    ]
    for i, s in enumerate(seq2_msgs, 1):
        add_list_item(doc, f"({i})", s, level=4)
    add_image_with_caption(doc, "sequence_diagram_ticket_vlm_aquos.png", "Gambar 3.7 Sequence Diagram Scan SPK AI VLM dan Fallback OCR (UC-02, UC-03)", max_width_cm=13.5)

    add_heading_item(doc, "c)", "Sequence Diagram Pelaporan dan Penyelesaian Teknis (UC-02, UC-04, UC-06)", level=4)
    add_para(
        doc,
        "Skenario ini memodelkan alur pelaporan teknis saat Pengguna (Admin atau Teknisi) memperbarui tiket servis di lapangan melalui antarmuka Web/PWA, mengompresi foto bukti kunjungan dan selesai via HTML5 Canvas, serta memfinalisasi status pengerjaan. Komponen yang berkolaborasi meliputi:",
    )
    seq3_comp = [
        ("Aktor Pengguna (Admin/Teknisi): ", "Pelaksana pelaporan teknis yang mengakses Aquos Platinum melalui smartphone PWA maupun desktop."),
        ("<<boundary>> :TicketForm: ", "Antarmuka formulir ubah/pelaporan tiket pada ticket-form.tsx (halaman tickets/edit.tsx)."),
        ("<<utility>> :ImageCompressor: ", "Utilitas kompresi gambar sisi klien berbasis HTML5 Canvas (image-compressor.ts)."),
        ("<<controller>> :TicketController: ", "Pengendali pembaruan tiket servis (ServiceTicketController.php)."),
        ("<<storage>> :StorageDisk(S3): ", "Media penyimpanan berkas foto (disk public di lokal atau Cloud Storage S3 di cloud)."),
        ("<<database>> :PostgreSQL: ", "Basis data relasional tabel service_tickets."),
    ]
    for i, (h, b) in enumerate(seq3_comp, 1):
        add_list_item(doc, f"({i})", b, level=4, bold_lead=h)
    add_para(doc, "Rincian urutan aliran pesan:", space_before=4, space_after=2)
    seq3_msgs = [
        "Pengguna membuka formulir Edit Tiket (/tickets/{id}/edit) melalui antarmuka :TicketForm.",
        "Pengguna mengisi jam mulai dan selesai, memilih jenis pengerjaan (work_types), serta menuliskan catatan diagnosis/tindakan teknis.",
        "Pengguna mengambil atau memilih Foto Kunjungan (visit_photo) dan Foto Selesai (completion_photo).",
        ":TicketForm meneruskan berkas citra mentah ke utilitas :ImageCompressor (compressImage) dengan batas maks. 1600x1600 piksel dan kualitas JPEG 0.82 menggunakan HTML5 Canvas, sehingga ukuran berkas menyusut di bawah 500 KB.",
        "Pengguna mengubah status pengerjaan menjadi 'selesai' dan menekan tombol simpan.",
        ":TicketForm mengirimkan permintaan multipart POST /tickets/{id}?_method=PUT (method spoofing Laravel) ke :TicketController.",
        ":TicketController menyimpan berkas foto ke :StorageDisk(S3) melalui storePublicly() dan memperoleh URL publik berkas.",
        ":TicketController mengeksekusi pembaruan baris pada tabel service_tickets di :PostgreSQL, lalu mengembalikan redirect ke /dashboard disertai pesan 'Tiket berhasil diperbarui'.",
    ]
    for i, s in enumerate(seq3_msgs, 1):
        add_list_item(doc, f"({i})", s, level=4)
    add_image_with_caption(doc, "sequence_diagram_report_aquos.png", "Gambar 3.8 Sequence Diagram Pelaporan dan Penyelesaian Teknis (UC-02, UC-04, UC-06)", max_width_cm=13.5)

    # ==========================================================
    # 2b. Perancangan Perangkat Lunak : Flowchart
    # ==========================================================
    add_heading_item(doc, "b.", "Perancangan Perangkat Lunak : Flowchart", level=2)
    add_para(doc, pjoin(478, 481))

    add_heading_item(doc, "1)", "Flowchart Sistem Utama Aquos Platinum", level=3)
    add_para(
        doc,
        "Flowchart sistem utama memodelkan alur logika program secara menyeluruh, mulai dari proses autentikasi hingga akses fitur operasional pelaporan teknis yang digunakan bersama oleh Admin dan Teknisi, serta pembatasan hak akses khusus Admin pada menu Kelola Pengguna:",
    )
    add_list_item(doc, "a)", "Pengguna mengakses rute /login dan memasukkan email serta kata sandi (atau passkey). Sistem memvalidasi kredensial melalui Laravel Fortify dan Hash::check(); jika gagal, pesan error dikembalikan ke formulir login.", level=4, bold_lead="Inisialisasi & Autentikasi: ")
    add_list_item(doc, "b)", "Jika valid, sistem menampilkan Dashboard Aquos Platinum (/dashboard) yang memuat ringkasan statistik, filter pencarian, dan daftar tiket untuk peran Admin maupun Teknisi:", level=4, bold_lead="Dashboard & Operasional Terpadu (Admin dan Teknisi): ")
    for i, txt_op in enumerate([
        "Membuat atau memindai tiket baru (melalui AI Vision Groq/Gemini dengan fallback OCR Tesseract.js atau input manual).",
        "Melengkapi laporan teknis pada tiket (jenis pengerjaan, jam kerja, catatan, Foto Kunjungan dan Foto Selesai terkompresi HTML5 Canvas, detail WhatsApp/Maps, serta toggle status Belum Selesai / Selesai).",
        "Menyaring, mencari tiket, mengekspor rekapitulasi laporan ke format CSV (kompatibel Excel), serta mengelola profil akun.",
    ], 1):
        add_list_item(doc, f"({i})", txt_op, level=4)
    add_list_item(doc, "c)", "Apabila pengguna memilih menu Kelola Pengguna (/users), sistem memeriksa peran pengguna. Hanya pengguna dengan role = 'admin' yang diizinkan mengelola data akun; akses selain Admin akan ditolak (HTTP 403).", level=4, bold_lead="Hak Akses Khusus Admin (Kelola Pengguna): ")
    add_list_item(doc, "d)", "Seluruh operasi perubahan data dieksekusi ke basis data PostgreSQL dan penyimpanan foto Storage/S3 hingga pengguna memilih Logout untuk mengakhiri sesi.", level=4, bold_lead="Persistensi Data & Terminasi Sesi: ")
    add_image_with_caption(doc, "flowchart_sistem_utama_aquos.png", "Gambar 3.9 Flowchart Sistem Utama Aquos Platinum", max_width_cm=13.5)

    add_heading_item(doc, "2)", "Flowchart Pipeline Scan SPK (AI Vision & Fallback OCR)", level=3)
    add_para(
        doc,
        "Flowchart ini menjelaskan logika pemrosesan foto dokumen SPK Sharp menggunakan AI Vision (Groq / Gemini) beserta jalur cadangan otomatis ke Tesseract.js OCR lokal di peramban:",
    )
    fc2_steps = [
        ("a)", "Akuisisi & Validasi Berkas: ", "Pengguna menekan tombol 'Scan Dokumen' pada formulir tiket dan memotret atau memilih foto SPK. Sistem memvalidasi tipe gambar (JPEG/JPG/PNG/WEBP) dan ukuran maksimal 10 MB."),
        ("b)", "Kompresi Awal & Cek Konektivitas: ", "Sistem mengompresi gambar di peramban melalui HTML5 Canvas dan memeriksa status jaringan (navigator.onLine)."),
        ("c)", "Jalur AI Vision (Online): ", "Jika online, permintaan POST /tickets/scan-document dikirim ke server. Citra dikonversi ke Base64 bersama system prompt SPK Sharp, lalu dikirim ke provider AI Vision (default Groq model qwen/qwen3.8-27b atau Gemini). Keluaran JSON diparsing ke objek ParsedDocumentData DTO."),
        ("d)", "Jalur Fallback OCR Lokal: ", "Apabila perangkat offline atau layanan AI gagal (kuota habis/timeout), sistem otomatis beralih ke Tesseract.js OCR lokal dengan preprocessing grayscale dan kontras serta parser regex (parseRepairDocument)."),
        ("e)", "Review & Auto-Fill Formulir: ", "Hasil pembacaan ditampilkan di layar pratinjau untuk ditinjau pengguna sebelum diterapkan otomatis (auto-fill) ke kolom TicketForm."),
        ("f)", "Persistensi Basis Data: ", "Setelah pengguna melengkapi atau mengoreksi data dan menekan Simpan, sistem mengirim POST /tickets untuk menyimpan rekaman ke tabel service_tickets di PostgreSQL."),
    ]
    for m, h, b in fc2_steps:
        add_list_item(doc, m, b, level=4, bold_lead=h)
    add_image_with_caption(doc, "flowchart_ekstraksi_vlm_aquos.png", "Gambar 3.10 Flowchart Pipeline Scan SPK (AI Vision dan Fallback OCR)", max_width_cm=13.5)

    add_heading_item(doc, "3)", "Flowchart Algoritma Kompresi Citra Klien HTML5 Canvas", level=3)
    add_para(doc, ptxt(530))
    add_list_item(doc, "a)", "Modul utilitas image-compressor.ts menerima objek File foto yang dipilih atau dipotret pengguna melalui Web App / PWA.", level=4, bold_lead="Penerimaan Berkas Masukan: ")
    add_list_item(doc, "b)", ptxt(534).split(":", 1)[1].strip(), level=4, bold_lead="Validasi Tipe Citra: ")
    add_list_item(doc, "c)", ptxt(535).split(":", 1)[1].strip(), level=4, bold_lead="Alokasi Memori Virtual & Pemuatan Citra: ")
    add_list_item(doc, "d)", ptxt(536).split(":", 1)[1].strip(), level=4, bold_lead="Evaluasi Dimensi & Penskalaan Proporsional: ")
    add_list_item(doc, "(1)", ptxt(537), level=4)
    add_list_item(doc, "(2)", ptxt(538), level=4)
    add_list_item(doc, "e)", pjoin(539, 540, 543).split(":", 1)[1].strip(), level=4, bold_lead="Resampling Elemen Canvas Off-Screen: ")
    add_list_item(doc, "f)", pjoin(544, 545).split(":", 1)[1].strip(), level=4, bold_lead="Kuantisasi JPEG & Rekonstruksi Berkas: ")
    add_list_item(doc, "g)", ptxt(546).split(":", 1)[1].strip(), level=4, bold_lead="Hasil Reduksi Berkas: ")
    add_image_with_caption(doc, "flowchart_kompresi_canvas_aquos.png", clean_text(orig.paragraphs[552].text), max_width_cm=13.5)

    # ==========================================================
    # 3. ANALISA & PEMBAHASAN
    # ==========================================================
    add_heading_item(doc, "3.", "Analisa & Pembahasan", level=1, space_before=12, space_after=6)
    add_para(doc, ptxt(556))

    add_heading_item(doc, "a.", "Pembahasan Algoritma", level=2)
    add_para(doc, ptxt(558))

    add_heading_item(doc, "1)", "Algoritma Ekstraksi Dokumen Vision-Language Model (VLM)", level=3)
    add_heading_item(doc, "a)", "Konsep Dasar dan Rasionalitas Pemilihan Metode VLM", level=4)
    add_para(doc, pjoin(561, 564))
    for m, idx in [("1)", 565), ("2)", 566), ("3)", 569)]:
        t = ptxt(idx)
        h, b = t.split(":", 1)
        add_list_item(doc, m, b.strip(), level=4, bold_lead=h.strip() + ": ")

    add_heading_item(doc, "b)", "Alur Eksekusi Komputasi Algoritma VLM", level=4)
    add_para(doc, ptxt(571))
    vlm_stages = [
        ("(1)", ptxt(572)),
        ("(2)", ptxt(575)),
        ("(3)", pjoin(576, 577)),
        ("(4)", pjoin(578, 581, 582).replace("pembukaan formulir manual kosong", "fallback OCR lokal (Tesseract.js) atau pengisian formulir manual")),
        ("(5)", ptxt(583).replace("Admin Service Center bertindak", "Pengguna (Admin atau Teknisi) bertindak")),
    ]
    for m, t in vlm_stages:
        h, b = t.split(":", 1)
        add_list_item(doc, m, b.strip(), level=4, bold_lead=h.strip() + ": ")

    add_heading_item(doc, "c)", "Notasi Algoritma Formal (Pseudocode Ekstraksi Dokumen VLM)", level=4)
    add_para(doc, ptxt(585))
    listing_3_1 = [
        "ALGORITMA EkstraksiDokumenSPK_VLM",
        "MASUKAN : BerkasGambar (File formulir fisik SPK Sharp format JPEG/PNG/WEBP)",
        "KELUARAN: ObjekDTO_ParsedData (Data terstruktur 15 entitas dokumen SPK)",
        "DEKLARASI:",
        "  base64Data, mimeType, promptTeks, skemaJSON : String",
        "  payloadHTTP, responseAPI, dataArray : Objek / Array",
        "LANGKAH-LANGKAH:",
        "  1. JIKA UkuranBerkas(BerkasGambar) > 10 MB ATAU FormatTidakValid(BerkasGambar) MAKA",
        "       LEMPAR PengecualianValidasi('Format atau ukuran berkas tidak memenuhi syarat')",
        "     AKHIR JIKA",
        "  2. base64Data <- EncodeBase64(BacaBiner(BerkasGambar))",
        "  3. mimeType   <- DapatkanMimeType(BerkasGambar)",
        "  4. promptTeks <- BangunSystemPromptSpkSharp()",
        "  5. skemaJSON  <- BangunSkemaResponJson()",
        "  6. payloadHTTP <- SusunPayload({",
        "       model: 'qwen/qwen3.8-27b',",
        "       messages: [{ role: 'user', content: [",
        "         { type: 'text', text: promptTeks },",
        "         { type: 'image_url', url: 'data:' + mimeType + ';base64,' + base64Data }",
        "       ]}],",
        "       temperature: 0.1,",
        "       response_format: { type: 'json_object' }",
        "     })",
        "  7. COBA",
        "       responseAPI <- KirimHttpPost(EndpointAPI, payloadHTTP, Timeout=30s, Retry=2)",
        "       JIKA responseAPI.Status == 429 MAKA",
        "         LEMPAR PengecualianKuota('Batas kuota API terlampaui')",
        "       AKHIR JIKA",
        "       JIKA responseAPI.Gagal MAKA",
        "         LEMPAR PengecualianAPI('Gangguan layanan VLM')",
        "       AKHIR JIKA",
        "       dataArray <- ParseJson(responseAPI.Body.Choices[0].Message.Content)",
        "       NormalisasiDataEntitas(dataArray)",
        "       KEMBALIKAN ParsedDocumentData::fromArray(dataArray)",
        "     TANGKAP Pengecualian e MAKA",
        "       CatatLogKesalahan(e.Pesan)",
        "       AktifkanFallbackOcrAtauFormManual()",
        "       LEMPAR e",
        "     AKHIR COBA",
        "SELESAI ALGORITMA",
    ]
    add_listing_block(doc, "Listing 3.1 Pseudocode Ekstraksi Dokumen SPK Berbasis VLM", listing_3_1)

    add_heading_item(doc, "d)", "Evaluasi Kinerja dan Hasil Pengujian Akurasi Algoritma VLM", level=4)
    add_para(
        doc,
        "Evaluasi empiris terhadap akurasi ekstraksi metode VLM diuji menggunakan 20 (dua puluh) sampel fisik lembar formulir SPK Sharp yang diperoleh selama pelaksanaan Kerja Praktek di Mainwork Service Center PT. Sharp Electronics Indonesia cabang Pulogadung. Sampel pengujian mencakup lembar SPK dengan cetakan mesin (printer dot-matrix/inkjet) serta lembar SPK dengan catatan tulisan tangan teknisi lapangan. Hasil pengujian akurasi ekstraksi per entitas data dirangkum pada Tabel 3.13 berikut:",
    )
    add_styled_table(
        doc,
        "Tabel 3.13 Evaluasi Kinerja dan Akurasi Ekstraksi AI VLM Berdasarkan Entitas Data SPK Sharp",
        ["No", "Entitas Data Target", "Tipe Data Format", "Akurasi SPK Cetak (%)", "Akurasi Tulisan Tangan (%)", "Catatan Evaluasi Lapangan"],
        [
            ["1", "Nomor Notifikasi SPK", "VARCHAR(255)", "100%", "95%", "Format numerik 10 digit Sharp terbaca sangat presisi tanpa distorsi."],
            ["2", "Nama Konsumen", "VARCHAR(255)", "100%", "90%", "Teks cetak terbaca sempurna; gelar 'BP/IBU' berhasil dibersihkan otomatis."],
            ["3", "Nomor Telepon / HP", "VARCHAR(255)", "100%", "95%", "Format numerik nomor ponsel 08xx/62xx tervalidasi dan dinormalisasi."],
            ["4", "Model Unit Sharp", "VARCHAR(255)", "95%", "85%", "Kombinasi huruf kapital & angka model (misal: AH-XP10UHY) teridentifikasi tepat."],
            ["5", "Nomor Seri (Serial Number)", "VARCHAR(255)", "95%", "85%", "Karakter alfanumerik pada stiker barcode terbaca dengan baik."],
            ["6", "Keluhan Konsumen", "TEXT", "90%", "85%", "Deskripsi keluhan awal (misal: Unit Tidak Dingin, Timer Kedip) terekstraksi utuh."],
            ["7", "Gejala Kerusakan Fisik", "TEXT", "90%", "80%", "Catatan teknis lapangan terekstraksi sesuai konteks komponen yang rusak."],
        ],
        col_widths_cm=[0.8, 2.7, 2.2, 1.8, 2.1, 4.4],
        font_size=9.0,
        no_italic_cols={0, 2, 3, 4},
        center_cols={0, 3, 4},
    )

    add_heading_item(doc, "e)", "Analisis Dampak Efisiensi Ekstraksi AI VLM", level=4)
    add_para(
        doc,
        "Berdasarkan hasil evaluasi empiris pada Tabel 3.13, implementasi metode Vision-Language Model memberikan dampak efisiensi yang sangat signifikan terhadap operasional administrasi PT. Sharp Electronics Indonesia:",
    )
    for m, idx in [("(1)", 602), ("(2)", 605)]:
        t = ptxt(idx)
        h, b = t.split(":", 1)
        add_list_item(doc, m, b.strip(), level=4, bold_lead=h.strip() + ": ")

    add_heading_item(doc, "2)", "Algoritma Kompresi Citra Berbasis HTML5 Canvas", level=3)
    add_heading_item(doc, "a)", "Landasan Masalah dan Rasionalitas Kompresi Sisi Klien", level=4)
    add_para(doc, ptxt(609))
    for m, idx in [("(1)", 610), ("(2)", 611)]:
        t = ptxt(idx)
        h, b = t.split(":", 1)
        add_list_item(doc, m, b.strip(), level=4, bold_lead=h.strip() + ": ")
    add_para(doc, ptxt(615))

    add_heading_item(doc, "b)", "Formulasi Matematis Preservasi Rasio Aspek dan Kompresi DCT", level=4)
    add_para(doc, ptxt(617))
    add_list_item(doc, "(1)", ptxt(619), level=4, bold_lead="Formulasi Matematis Preservasi Rasio Aspek (Aspect Ratio Scaling): ")
    add_list_item(doc, "(a)", ptxt(620), level=4)
    add_list_item(doc, "(b)", ptxt(621), level=4)
    add_list_item(doc, "(2)", ptxt(625), level=4, bold_lead="Manajemen Memori Virtual & Pelepasan Referensi (Memory Leak Prevention): ")
    add_list_item(doc, "(3)", pjoin(627, 628), level=4, bold_lead="Kuantisasi Kompresi DCT JPEG & Rekonstruksi Objek File: ")

    add_heading_item(doc, "c)", "Notasi Algoritma Formal (Pseudocode Kompresi Citra Canvas)", level=4)
    add_para(doc, ptxt(630))
    listing_3_2 = [
        "ALGORITMA KompresiCitraKlien_HTML5Canvas",
        "MASUKAN : BerkasFoto (Objek File kamera mentah dari input ponsel teknisi),",
        "          LebarMaks = 1600, TinggiMaks = 1600, Kualitas = 0.82",
        "KELUARAN: BerkasTerkompresi (Objek File JPEG teroptimasi ukuran ringkas)",
        "DEKLARASI:",
        "  objekURL : String; img : HTMLImageElement",
        "  w, h, w_baru, h_baru : Integer",
        "  canvas : HTMLCanvasElement; ctx : CanvasRenderingContext2D",
        "LANGKAH-LANGKAH:",
        "  1. JIKA TipeBerkas(BerkasFoto) BUKAN DIAWALI DENGAN 'image/' MAKA",
        "       KEMBALIKAN BerkasFoto // Kembalikan berkas asli tanpa proses",
        "     AKHIR JIKA",
        "  2. objekURL <- URL.createObjectURL(BerkasFoto)",
        "  3. img <- BuatElemenGambar(objekURL)",
        "  4. TUNGGU img.onload SELESAI:",
        "       URL.revokeObjectURL(objekURL) // Bebaskan alokasi memori virtual",
        "  5. w <- img.width; h <- img.height",
        "  6. JIKA (w > LebarMaks) ATAU (h > TinggiMaks) MAKA",
        "       JIKA (w / h) > (LebarMaks / TinggiMaks) MAKA",
        "         h_baru <- Bulatkan((h * LebarMaks) / w)",
        "         w_baru <- LebarMaks",
        "       SEBALIKNYA",
        "         w_baru <- Bulatkan((w * TinggiMaks) / h)",
        "         h_baru <- TinggiMaks",
        "       AKHIR JIKA",
        "     SEBALIKNYA",
        "       w_baru <- w; h_baru <- h",
        "     AKHIR JIKA",
        "  7. canvas <- InisialisasiCanvas(w_baru, h_baru)",
        "  8. ctx <- canvas.getContext('2d')",
        "  9. ctx.drawImage(img, 0, 0, w_baru, h_baru) // Resampling bicubic smoothing",
        " 10. canvas.toBlob(FungsiCallback(blobCitra) {",
        "       BerkasTerkompresi <- BuatFileBaru(blobCitra, GantiEkstensi(BerkasFoto.Name, '.jpg'), 'image/jpeg')",
        "       KEMBALIKAN BerkasTerkompresi",
        "     }, 'image/jpeg', Kualitas)",
        "SELESAI ALGORITMA",
    ]
    add_listing_block(doc, "Listing 3.2 Pseudocode Kompresi Citra Klien Berbasis HTML5 Canvas", listing_3_2)

    add_heading_item(doc, "d)", "Evaluasi Kinerja Reduksi Ukuran dan Durasi Transmisi Data", level=4)
    add_para(
        doc,
        "Pengujian efektivitas algoritma kompresi citra dilakukan secara langsung menggunakan smartphone operasional teknisi terhadap 5 (lima) sampel foto kondisi unit servis riil di lokasi pelanggan PT. Sharp Electronics Indonesia (Unit AC Inverter, Smart TV 50 Inci, Kulkas Side-by-Side, Modul PCB, dan Penggantian Panel Layar) melalui jaringan seluler 4G LTE komersial. Hasil pengujian komparasi disajikan pada Tabel 3.14:",
    )
    t24_headers = [clean_text(c.text) for c in orig.tables[24].rows[0].cells]
    t24_rows = [[clean_text(c.text) for c in r.cells] for r in orig.tables[24].rows[1:]]
    add_styled_table(
        doc,
        "Tabel 3.14 Komparasi Ukuran Berkas dan Durasi Transmisi Data Sebelum vs Sesudah Kompresi Canvas",
        t24_headers,
        t24_rows,
        col_widths_cm=[0.8, 2.7, 1.8, 1.8, 1.5, 1.4, 1.4, 2.6],
        font_size=8.5,
        no_italic_cols={0, 2, 3, 4, 5, 6, 7},
        center_cols={0, 2, 3, 4, 5, 6, 7},
    )

    add_heading_item(doc, "e)", "Analisis Dampak Efisiensi Kompresi Citra Lapangan", level=4)
    add_para(doc, pjoin(690, 693).replace("Tabel 3.13", "Tabel 3.14"))

    # 3b. Rancangan Layar
    add_heading_item(doc, "b.", "Rancangan Layar", level=2)
    add_para(doc, ptxt(696))

    add_heading_item(doc, "1)", "Halaman Landing Page", level=3)
    add_image_with_caption(doc, img_path_of(12), "Gambar 3.12 Rancangan Halaman Landing Page", max_width_cm=13.0)
    add_para(doc, pjoin(700, 703))

    add_heading_item(doc, "2)", "Halaman Login", level=3)
    add_image_with_caption(doc, img_path_of(13), "Gambar 3.13 Rancangan Halaman Login", max_width_cm=13.0)
    add_para(doc, ptxt(707))

    add_heading_item(doc, "3)", "Halaman Dashboard Utama", level=3)
    add_image_with_caption(doc, img_path_of(14), "Gambar 3.14 Rancangan Halaman Dashboard Utama", max_width_cm=13.0)
    add_para(doc, pjoin(711, 714))

    add_heading_item(doc, "4)", "Fitur Tambah Notif", level=3)
    add_image_with_caption(doc, img_path_of(15), "Gambar 3.15 Rancangan Halaman Dashboard Fitur Tambah Notif", max_width_cm=13.0)
    add_para(doc, pjoin(718, 721), space_after=4)
    for i, idx in enumerate([722, 723, 724, 725, 726, 727, 728], 1):
        add_list_item(doc, f"({i})", ptxt(idx), level=4)

    add_heading_item(doc, "5)", "Fitur Tabel", level=3)
    add_image_with_caption(doc, img_path_of(16), "Gambar 3.16 Rancangan Halaman Dashboard Fitur Tabel", max_width_cm=13.0)
    add_para(doc, pjoin(732, 735).replace("Gambar 3.17", "Gambar 3.16"))

    add_heading_item(doc, "6)", "Fitur Profil & Akun", level=3)
    add_image_with_caption(doc, img_path_of(17), "Gambar 3.17 Rancangan Halaman Dashboard Fitur Profil & Akun", max_width_cm=13.0)
    add_para(doc, pjoin(739, 742).replace("Gambar 3.18", "Gambar 3.17"))

    add_heading_item(doc, "7)", "Fitur Kelola Pengguna", level=3)
    add_image_with_caption(doc, img_path_of(18), "Gambar 3.18 Rancangan Halaman Dashboard Fitur Kelola Pengguna", max_width_cm=13.0)
    add_para(doc, ptxt(745).replace("Gambar 3.19 Rancangan Halaman Dashboard Fitur Kelola Pengguna", "").replace("Gambar 3.19", "Gambar 3.18").strip())

    # 3c. Implementasi Antarmuka
    add_heading_item(doc, "c.", "Implementasi Antarmuka", level=2)
    add_para(doc, ptxt(748))

    add_heading_item(doc, "1)", "Halaman Landing Page", level=3)
    add_image_with_caption(doc, img_path_of(19), "Gambar 3.19 Implementasi Halaman Landing Page", max_width_cm=13.0)
    add_para(doc, ptxt(754).replace("Gambar 3.20", "Gambar 3.19"))

    add_heading_item(doc, "2)", "Halaman Login", level=3)
    add_image_with_caption(doc, img_path_of(20), "Gambar 3.20 Implementasi Halaman Login", max_width_cm=13.0)
    add_para(doc, ptxt(758).replace("Gambar 3.21", "Gambar 3.20"))

    add_heading_item(doc, "3)", "Halaman Dashboard Utama", level=3)
    add_image_with_caption(doc, img_path_of(21), "Gambar 3.21 Implementasi Halaman Dashboard Utama", max_width_cm=13.0)
    add_para(doc, ptxt(764).replace("Gambar 3.22", "Gambar 3.21"))

    add_heading_item(doc, "4)", "Fitur Tambah Notif", level=3)
    add_image_with_caption(doc, img_path_of(22), "Gambar 3.22 Implementasi Halaman Dashboard Fitur Tambah Notif", max_width_cm=13.0)
    add_para(doc, ptxt(771).replace("Gambar 3.23", "Gambar 3.22"))

    add_heading_item(doc, "5)", "Fitur Kartu", level=3)
    add_image_with_caption(doc, img_path_of(23), "Gambar 3.23 Implementasi Halaman Dashboard Fitur Kartu", max_width_cm=13.0)
    add_para(doc, ptxt(777).replace("Gambar 3.24", "Gambar 3.23"))

    add_heading_item(doc, "6)", "Fitur Tabel", level=3)
    add_image_with_caption(doc, img_path_of(24), "Gambar 3.24 Implementasi Halaman Dashboard Fitur Tabel", max_width_cm=13.0)
    add_para(doc, ptxt(783).replace("Gambar 3.25", "Gambar 3.24"))

    add_heading_item(doc, "7)", "Fitur Profil & Akun", level=3)
    add_image_with_caption(doc, img_path_of(25), "Gambar 3.25 Implementasi Halaman Dashboard Fitur Profil & Akun", max_width_cm=13.0)
    add_para(doc, pjoin(787, 790).replace("Gambar 3.26", "Gambar 3.25"))

    add_heading_item(doc, "8)", "Fitur Kelola Pengguna", level=3)
    add_image_with_caption(doc, img_path_of(26), "Gambar 3.26 Implementasi Halaman Dashboard Fitur Kelola Pengguna", max_width_cm=13.0)
    add_para(doc, ptxt(794).replace("Gambar 3.27", "Gambar 3.26"))

    saved_path = OUT_DOCX
    try:
        doc.save(OUT_DOCX)
        print(f"Saved formatted document to {OUT_DOCX}")
    except PermissionError:
        saved_path = "LAPORAN BAB III (REVISI AQUOS PLATINUM) - TERBARU.docx"
        doc.save(saved_path)
        print(f"Note: {OUT_DOCX} is currently open in Word, so saved updated version to {saved_path}")
    try:
        shutil.copy2(saved_path, SRC_DOCX)
        print(f"Also updated {SRC_DOCX}")
    except PermissionError:
        print(f"Note: {SRC_DOCX} is currently open in another app (e.g. Word), so please view {saved_path}.")


if __name__ == "__main__":
    main()
