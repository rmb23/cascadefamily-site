#!/usr/bin/env python3
"""Keep the 2008 Utah water list as page 1 and add the ADA supplement table."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent.parent
ORIGINAL = ROOT / "assets" / "WaterFluoridationLevelsUtah-2008.pdf"
OUTPUT = ROOT / "assets" / "WaterFluoridationLevelsUtah.pdf"

ADA_ROWS = [
    ["Age", "<0.3 ppm", "0.3–0.6 ppm", ">0.6 ppm"],
    ["Birth–6 months", "None", "None", "None"],
    ["6 months–3 years", "0.25 mg/day", "None", "None"],
    ["3–6 years", "0.50 mg/day", "0.25 mg/day", "None"],
    ["6–16 years", "1.0 mg/day", "0.50 mg/day", "None"],
]


def ada_page_bytes() -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
        title="ADA fluoride supplement recommendations",
        author="Cascade Family Dental",
    )
    title = ParagraphStyle(
        "AdaTitle",
        fontName="Times-Bold",
        fontSize=16,
        leading=20,
        alignment=1,
        spaceAfter=10,
    )
    body = ParagraphStyle(
        "AdaBody",
        fontName="Times-Roman",
        fontSize=11,
        leading=14,
        spaceAfter=8,
    )
    note = ParagraphStyle(
        "AdaNote",
        fontName="Times-Roman",
        fontSize=10,
        leading=13,
        spaceBefore=10,
    )
    header = ParagraphStyle(
        "AdaHeader",
        fontName="Times-Bold",
        fontSize=10,
        leading=13,
        alignment=1,
    )
    cell = ParagraphStyle(
        "AdaCell",
        fontName="Times-Roman",
        fontSize=10,
        leading=13,
        alignment=1,
    )
    age = ParagraphStyle(
        "AdaAge",
        fontName="Times-Roman",
        fontSize=10,
        leading=13,
        alignment=0,
    )

    table_data = []
    for row_index, row in enumerate(ADA_ROWS):
        styled = []
        for col_index, value in enumerate(row):
            if row_index == 0:
                styled.append(Paragraph(value, header))
            elif col_index == 0:
                styled.append(Paragraph(value, age))
            else:
                styled.append(Paragraph(value, cell))
        table_data.append(styled)

    table = Table(table_data, colWidths=[1.7 * inch, 1.5 * inch, 1.6 * inch, 1.5 * inch])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.93, 0.93, 0.93)),
                ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
                ("GRID", (0, 0), (-1, -1), 0.6, colors.black),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("ALIGN", (1, 1), (-1, -1), "CENTER"),
            ]
        )
    )

    story = [
        Paragraph("ADA fluoride supplement recommendations", title),
        Paragraph(
            "Daily fluoride supplement doses recommended by the American Dental Association, "
            "by age and by the fluoride level in drinking water.",
            body,
        ),
        Paragraph("Fluoride ion level in drinking water", body),
        table,
        Paragraph("1.0 ppm = 1 mg/L.", note),
        Spacer(1, 8),
        Paragraph(
            "Ask our office before giving a fluoride supplement. The first page of this PDF "
            "lists Utah community water systems by fluoride level, dated June 1, 2008.",
            note,
        ),
    ]
    doc.build(story)
    return buffer.getvalue()


def main() -> None:
    if not ORIGINAL.is_file():
        raise SystemExit(f"Missing original PDF: {ORIGINAL}")
    original = PdfReader(str(ORIGINAL))
    if len(original.pages) != 1:
        raise SystemExit("Original Utah water PDF must stay one page")
    writer = PdfWriter()
    writer.add_page(original.pages[0])
    writer.add_page(PdfReader(BytesIO(ada_page_bytes())).pages[0])
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("wb") as handle:
        writer.write(handle)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
