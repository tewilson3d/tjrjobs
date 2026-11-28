#!/usr/bin/env python
"""
Convert an application markdown document into an ATS-safe .docx and/or .pdf.

USAGE
    python scripts/export_doc.py <path-to.md> [...] [--company NAME] [--kind KIND]
           [--format docx|pdf|both] [--size PT] [--margin IN] [--name NAME]

EXAMPLES
    # Whole packet, both formats
    python scripts/export_doc.py applications/2026-11-24-company-role/resume.md \\
                                 applications/2026-11-24-company-role/cover-letter.md \\
                                 --company "Company"

    # Every drafted packet at once
    python scripts/export_doc.py applications/*/resume.md applications/*/cover-letter.md

    # Tighten to force two pages
    python scripts/export_doc.py <file.md> --size 10 --margin 0.5

Output lands in the document's own folder under `submitted/`, named per the convention in
CLAUDE.md: "Applicant Name - Resume - Company.docx". The applicant name comes from
the top-level heading in resume-master.md, unless --name is supplied explicitly.

DESIGN NOTE
    The markdown is parsed **once** into a block list, then rendered to .docx and .pdf from
    that same list. The two files cannot drift apart — which matters, because a recruiter
    may receive either one.

ATS SAFETY (deliberate — do not "improve" these)
    - Single column. No tables, text boxes, headers/footers, images, or multi-column flow.
    - Standard fonts, black text, standard section headings.
    - Bullets are real list paragraphs in .docx, not typed glyphs.
    - Markdown blockquotes are DROPPED: in this toolkit they are editorial notes,
      never content for the recipient.
"""

import argparse
import glob
import re
import sys
from pathlib import Path

MASTER_PATH = Path(__file__).resolve().parent.parent / "resume-master.md"

try:
    import docx
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Inches, Pt, RGBColor
except ImportError:
    sys.exit("python-docx is required:  pip install python-docx")


# ---------------------------------------------------------------- parsing --

INLINE = re.compile(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`|\[.+?\]\(.+?\))")


def inline_spans(text):
    """Split text into (chunk, bold, italic) triples."""
    spans = []
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            spans.append((part[2:-2], True, False))
        elif part.startswith("*") and part.endswith("*"):
            spans.append((part[1:-1], False, True))
        elif part.startswith("`") and part.endswith("`"):
            spans.append((part[1:-1], False, False))
        elif part.startswith("["):
            m = re.match(r"\[(.+?)\]\((.+?)\)", part)
            # Keep the visible label only — a raw URL reads as clutter and some
            # parsers mangle hyperlink fields.
            spans.append((m.group(1) if m else part, False, False))
        else:
            spans.append((part, False, False))
    return spans


def parse(md_text):
    """Markdown subset -> [(kind, text)] where kind is h1|sub|h2|h3|para|bullet."""
    blocks = []
    buffer = []
    bullet_open = False  # an indented line right after a bullet is that bullet, wrapped

    def flush():
        if buffer:
            blocks.append(("para", " ".join(buffer).strip()))
            buffer.clear()

    for raw in md_text.split("\n"):
        line = raw.strip()

        if not line:
            flush(); bullet_open = False
            continue
        if set(line) <= {"-"} and len(line) >= 3:  # horizontal rule
            flush(); bullet_open = False
            continue
        if line.startswith(">"):  # editorial note — never for the recipient
            flush(); bullet_open = False
            continue

        if line.startswith("# "):
            flush(); bullet_open = False; blocks.append(("h1", line[2:].strip())); continue
        if line.startswith("## "):
            flush(); bullet_open = False; blocks.append(("h2", line[3:].strip())); continue
        if line.startswith("### "):
            flush(); bullet_open = False; blocks.append(("h3", line[4:].strip())); continue
        if line.startswith(("- ", "* ")):
            flush(); blocks.append(("bullet", line[2:].strip())); bullet_open = True; continue

        # Wrapped continuation of the bullet above (source line indented, no marker).
        if bullet_open and raw[:1] in (" ", "\t"):
            kind, text = blocks[-1]
            blocks[-1] = (kind, text + " " + line)
            continue

        # Plain text: accumulate so wrapped source lines rejoin into one paragraph.
        bullet_open = False
        buffer.append(line)

    flush()

    # --- dirty-content guard -------------------------------------------------
    # Editorial content must never reach a recipient. Blockquotes are stripped by
    # design; everything else that smells editorial is a hard error so a leak fails
    # the export instead of shipping (a Track-strategy footer leaked into 11 PDFs
    # on 2026-08-02 — this guard exists because of that).
    DIRTY = re.compile(
        r"(\[NEED|_PENDING\b|\bTODO\b|\bREFRAME\b|see notes\.md|Drafted 20\d\d|"
        r"Regenerated 20\d\d|^\*(Hybrid )?Track [A-D])", re.I | re.M)
    for kind, text in blocks:
        m = DIRTY.search(text)
        if m:
            sys.exit(f"DIRTY CONTENT — refusing to export: block contains editorial "
                     f"marker {m.group(0)!r}:\n  [{kind}] {text[:120]}\n"
                     f"Move editorial notes to notes.md or a > blockquote, then re-run.")
    # -------------------------------------------------------------------------

    # The two lines right after the name are the title and contact line.
    for i, (kind, text) in enumerate(blocks):
        if kind == "h1":
            for j in (i + 1, i + 2):
                if j < len(blocks) and blocks[j][0] == "para":
                    blocks[j] = ("sub", blocks[j][1])
            break
    return blocks


# ------------------------------------------------------------------ docx --


def render_docx(blocks, out, font, size, margin, applicant_name):
    doc = docx.Document()
    doc.core_properties.author = applicant_name
    doc.core_properties.last_modified_by = applicant_name
    doc.core_properties.title = out.stem
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(margin)
        s.left_margin = s.right_margin = Inches(margin)

    normal = doc.styles["Normal"]
    normal.font.name = font
    normal.font.size = Pt(size)
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.05

    def runs(p, text):
        for chunk, bold, ital in inline_spans(text):
            r = p.add_run(chunk)
            r.bold, r.italic = bold, ital

    for kind, text in blocks:
        if kind == "h1":
            p = doc.add_paragraph()
            r = p.add_run(text); r.bold = True
            r.font.size = Pt(size + 10); r.font.color.rgb = RGBColor(0, 0, 0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(2)
        elif kind == "sub":
            p = doc.add_paragraph()
            runs(p, text)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(2)
        elif kind == "h2":
            p = doc.add_paragraph()
            r = p.add_run(text.upper()); r.bold = True
            r.font.size = Pt(size + 1); r.font.color.rgb = RGBColor(0, 0, 0)
            p.paragraph_format.space_before = Pt(11)
            p.paragraph_format.space_after = Pt(3)
        elif kind == "h3":
            p = doc.add_paragraph()
            r = p.add_run(text); r.bold = True
            r.font.size = Pt(size + 0.5)
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(1)
        elif kind == "bullet":
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.left_indent = Inches(0.22)
            runs(p, text)
        else:
            p = doc.add_paragraph()
            runs(p, text)

    doc.save(out)


# ------------------------------------------------------------------- pdf --


def render_pdf(blocks, out, font, size, margin, applicant_name):
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.pagesizes import LETTER
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import KeepTogether, ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Spacer

    base, bold, ital = "Helvetica", "Helvetica-Bold", "Helvetica-Oblique"
    faces = {
        "Calibri": ("calibri.ttf", "calibrib.ttf", "calibrii.ttf"),
        "Georgia": ("georgia.ttf", "georgiab.ttf", "georgiai.ttf"),
        "Arial":   ("arial.ttf", "arialbd.ttf", "ariali.ttf"),
    }
    files = faces.get(font)
    if files:
        fonts_dir = Path("C:/Windows/Fonts")
        try:
            pdfmetrics.registerFont(TTFont(font, fonts_dir / files[0]))
            pdfmetrics.registerFont(TTFont(font + "-B", fonts_dir / files[1]))
            pdfmetrics.registerFont(TTFont(font + "-I", fonts_dir / files[2]))
            pdfmetrics.registerFontFamily(font, normal=font, bold=font + "-B", italic=font + "-I")
            base, bold, ital = font, font + "-B", font + "-I"
        except Exception:
            pass  # fall back to Helvetica

    def esc(text):
        out_parts = []
        for chunk, b, i in inline_spans(text):
            chunk = chunk.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            if b:
                chunk = f"<b>{chunk}</b>"
            if i:
                chunk = f"<i>{chunk}</i>"
            out_parts.append(chunk)
        return "".join(out_parts)

    S = {
        "h1":     ParagraphStyle("h1", fontName=bold, fontSize=size + 10, leading=size + 12,
                                 alignment=TA_CENTER, spaceAfter=2),
        "sub":    ParagraphStyle("sub", fontName=base, fontSize=size, leading=size + 3,
                                 alignment=TA_CENTER, spaceAfter=2),
        "h2":     ParagraphStyle("h2", fontName=bold, fontSize=size + 1, leading=size + 3,
                                 spaceBefore=11, spaceAfter=3, keepWithNext=True),
        "h3":     ParagraphStyle("h3", fontName=bold, fontSize=size + 0.5, leading=size + 2.5,
                                 spaceBefore=8, spaceAfter=1, keepWithNext=True),
        "para":   ParagraphStyle("para", fontName=base, fontSize=size, leading=size * 1.32,
                                 spaceAfter=4),
        "bullet": ParagraphStyle("bullet", fontName=base, fontSize=size, leading=size * 1.32,
                                 spaceAfter=2),
    }
    S["date"] = ParagraphStyle("date", parent=S["para"], keepWithNext=True)

    story, pending = [], []

    def flush_bullets():
        if pending:
            story.append(ListFlowable(
                [ListItem(Paragraph(t, S["bullet"]), leftIndent=14) for t in pending],
                bulletType="bullet", bulletFontSize=size - 2.5, leftIndent=14, spaceAfter=3,
            ))
            pending.clear()

    role_start = None
    for kind, text in blocks:
        if kind == "bullet":
            pending.append(esc(text))
            continue
        flush_bullets()
        if kind in ("h2", "h3") and role_start is not None:
            story[role_start:] = [KeepTogether(story[role_start:])]
            role_start = None
        if kind == "h3":
            role_start = len(story)
        style = S["h2"] if kind == "h2" else S.get(kind, S["para"])
        if kind == "para" and re.match(r"^\*\*~?\d{4}\s*[–-]\s*\d{4}\*\*", text):
            style = S["date"]
        story.append(Paragraph(esc(text.upper() if kind == "h2" else text), style))
    flush_bullets()
    if role_start is not None:
        story[role_start:] = [KeepTogether(story[role_start:])]
    # NOTE: no trailing Spacer — a spacer after the final paragraph can overflow onto a
    # phantom blank page when the last page is nearly full.

    SimpleDocTemplate(
        str(out), pagesize=LETTER,
        topMargin=margin * inch, bottomMargin=margin * inch,
        leftMargin=margin * inch, rightMargin=margin * inch,
        title=out.stem, author=applicant_name,
    ).build(story)


# ------------------------------------------------------------------ main --


def infer_company(md_path):
    """2026-11-24-company-role -> Company; use --company for the full name."""
    stripped = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", md_path.parent.name)
    first = stripped.split("-")[0]
    return first.capitalize() if first else "Company"


def infer_kind(md_path):
    return "Cover Letter" if "cover" in md_path.stem.lower() else "Resume"


def filename_component(value, label):
    """Reject empty names and path characters instead of writing outside submitted/."""
    value = value.strip()
    if not value or re.search(r'[<>:"/\\|?*\x00-\x1f]', value):
        raise ValueError(f"{label} must be nonempty and contain no filename/path characters.")
    return value


def resolve_applicant_name(explicit_name=None, master_path=MASTER_PATH):
    """Use an explicit applicant name or the master heading; never a personal default."""
    if explicit_name is not None:
        return filename_component(explicit_name, "Applicant name")
    try:
        master_text = master_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ValueError("Cannot read resume-master.md; provide --name 'Applicant Name'.") from exc
    match = re.search(r"^#\s+(.+?)\s*$", master_text, re.MULTILINE)
    if not match:
        raise ValueError("resume-master.md needs a '# Applicant Name' heading, or provide --name.")
    return filename_component(match.group(1), "Applicant name")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("markdown", nargs="+", help="path(s) to .md — globs allowed")
    ap.add_argument("--company", help="company name for the filename (default: from folder)")
    ap.add_argument("--kind", help='"Resume" or "Cover Letter" (default: from filename)')
    ap.add_argument("--name", help="applicant name for filenames and metadata (default: resume-master.md heading)")
    ap.add_argument("--format", choices=["docx", "pdf", "both"], default="both")
    ap.add_argument("--font", default="Calibri")
    ap.add_argument("--size", type=float, default=10.5, help="body point size")
    ap.add_argument("--margin", type=float, default=0.6, help="page margin, inches")
    args = ap.parse_args()
    try:
        applicant_name = resolve_applicant_name(args.name)
        if args.company is not None:
            args.company = filename_component(args.company, "Company")
        if args.kind is not None:
            args.kind = filename_component(args.kind, "Document kind")
    except ValueError as exc:
        ap.error(str(exc))

    paths = []
    for pattern in args.markdown:
        hits = sorted(Path(p) for p in glob.glob(pattern))
        paths.extend(hits or ([Path(pattern)] if Path(pattern).exists() else []))
    if not paths:
        sys.exit("No matching markdown files.")

    for md_path in paths:
        company = args.company or infer_company(md_path)
        kind = args.kind or infer_kind(md_path)
        out_dir = md_path.parent / "submitted"
        out_dir.mkdir(exist_ok=True)
        stem = f"{applicant_name} - {kind} - {company}"

        blocks = parse(md_path.read_text(encoding="utf-8"))
        made = []
        if args.format in ("docx", "both"):
            p = out_dir / f"{stem}.docx"
            render_docx(blocks, p, args.font, args.size, args.margin, applicant_name)
            made.append(p.name)
        if args.format in ("pdf", "both"):
            p = out_dir / f"{stem}.pdf"
            render_pdf(blocks, p, args.font, args.size, args.margin, applicant_name)
            made.append(p.name)

        print(f"{md_path.parent.name}/{md_path.name}  ->  {', '.join(made)}")

    print("\nOpen the PDF and check the page count before attaching "
          "(pre-send checklist, 01-resume-guide.md).")


if __name__ == "__main__":
    main()
