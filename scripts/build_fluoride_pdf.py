#!/usr/bin/env python3
"""Build the Utah community water fluoride list and ADA supplement table."""
from __future__ import annotations

import json
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "_data" / "fluoride-levels.json"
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
            elif col_index == 0:                styled.append(Paragraph(value, age))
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
            "Ask our office before giving a fluoride supplement. The preceding pages list "
            "Utah community water systems by fluoride level.",
            note,
        ),
    ]
    doc.build(story)
    return buffer.getvalue()



def category(s):
    b = s["bands"]
    return b if b in ("L", "M", "H", "none") else "X"


def water_pages():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    systems = data["systems"]
    buf = BytesIO()
    c = canvas.Canvas(buf, pagesize=letter)
    W, H = letter
    margin = 36
    navy = colors.HexColor("#26364A")

    def para(text, y, size=9, leading=11.5, bold=False, color=colors.black):
        st = ParagraphStyle("p", fontName="Helvetica-Bold" if bold else "Helvetica",
                            fontSize=size, leading=leading, textColor=color)
        p = Paragraph(text, st)
        _, h = p.wrap(W - 2 * margin, 1000)
        p.drawOn(c, margin, y - h)
        return y - h

    def start(first=False):
        y = H - 34
        y = para("UTAH WATER FLUORIDE LEVELS" if first else "UTAH WATER FLUORIDE LEVELS (continued)",
                 y, 17, 21, True, navy) - 7
        if first:
            url = escape(data["source_url"], {'"': "&quot;"})
            y = para(
                f'<b>Source:</b> <link href="{url}" color="#26364A"><u>Utah Division of Drinking Water, '
                'Drinking Water Source Fluoride Test Results</u></link>, updated August 25, 2025. '
                'Most recent sample: August 5, 2025. Retrieved January 1, 2027.',
                y, 8.7, 11) - 3
            y = para(
                "Values are in parts per million (ppm); 1 ppm = 1 mg/L. Each system uses the latest published "
                "result for each of its sources. Some source results date back as far as 1998. "
                "Wholesale supplier results are used only when a system has no results of its own (marked †). "
                "Four systems marked ‡ use the Utah Dental Association's natural fluoride list of April 16, 2025.",
                y, 8.7, 11) - 3
            y = para(
                "<b>Other community water systems covered by the Utah data have fluoride levels under 0.3 ppm.</b> "
                "Use the &lt;0.3 ppm column of the ADA chart on the last page for those systems. "
                "The systems with no available level are named separately at the end of this list.",
                y, 8.7, 11) - 3
            y = para("<b>Private wells:</b> We assume private wells have fluoride levels similar to the water of "
                     "the nearby city or community.", y, 8.7, 11) - 10
        return y

    def footer(n):
        c.setStrokeColor(colors.HexColor("#BBBBBB"))
        c.setLineWidth(.5)
        c.line(margin, 30, W-margin, 30)
        c.setFont("Helvetica", 8)
        c.setFillColor(colors.HexColor("#444444"))
        c.drawString(margin, 19, "Cascade Family Dental  |  Ask our office before giving a fluoride supplement.")
        c.drawRightString(W-margin, 19, f"Page {n}")
        c.setFillColor(colors.black)

    cols = 3
    gap = 16
    cw = (W - 2*margin - gap*(cols-1)) / cols
    font = 8.5
    leading = 10.4

    def wrap(text, width, f="Helvetica", size=font):
        for mark in ("†", "‡", "*"):
            text = text.replace(" " + mark, "\u00a0" + mark)
        words = [w for w in text.split(" ") if w]
        lines = []
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if line and stringWidth(trial, f, size) > width:
                lines.append(line)
                line = word
            else:
                line = trial
        if line:
            lines.append(line)
        return lines

    def entry(s, cat):
        name = s["name"]
        if s.get("wholesale"):
            name += " †"
        if s["source"] == "Utah Dental Association":
            name += " ‡"
        val = s.get("range", "")
        if cat == "none":
            val = ""
        if s["id"] == "UTAH25031":
            name += " *"
        vw = stringWidth(val, "Helvetica", font)
        available = cw - 5 - (vw + 7 if val else 0)
        lines = wrap(name, available)
        # If a narrow value leaves too little room, keep normal wrapping.
        rows = []
        for i, line in enumerate(lines):
            rows.append((line, val if i == 0 else "", False))
        return rows

    state = {"page": 1, "col": 0, "top": 0, "y": 0}

    def next_col():
        if state["col"] < cols-1:
            state["col"] += 1
            state["y"] = state["top"]
        else:
            footer(state["page"])
            c.showPage()
            state["page"] += 1
            state["col"] = 0
            state["top"] = start(False)
            state["y"] = state["top"]

    def ensure(height):
        if state["y"] - height < 42:
            next_col()

    y = start(True)
    state["top"] = state["y"] = y

    sections = [
        ("M", "0.30–0.60 ppm fluoride", None),
        ("H", "Fluoride above 0.60 ppm", None),
        ("X", "Sources with different levels",
         "Sources fall in different dose levels. Ask our office which dose to use."),
        ("none", "No fluoride level available", "Ask our office or your water supplier."),
    ]
    for cat, heading, subtitle in sections:
        selected = [s for s in systems if category(s) == cat]
        counties = sorted(set(s["county"] for s in selected))
        ensure(65)
        x = margin + state["col"]*(cw+gap)
        c.setFillColor(colors.HexColor("#E8EDF1"))
        heads = wrap(heading, cw-8, "Helvetica-Bold", 9.5)
        hh = len(heads)*11.5 + 7
        c.rect(x, state["y"]-hh, cw, hh, fill=1, stroke=0)
        c.setFillColor(navy)
        c.setFont("Helvetica-Bold", 9.5)
        yy = state["y"]-12
        for line in heads:
            c.drawString(x+4, yy, line)
            yy -= 11.5
        c.setFillColor(colors.black)
        state["y"] -= hh+3
        if subtitle:
            for line in wrap(subtitle, cw):
                ensure(leading)
                x = margin + state["col"]*(cw+gap)
                c.setFont("Helvetica-Oblique", 8)
                c.drawString(x, state["y"]-font, line)
                state["y"] -= leading
        for county in counties:
            group = sorted([s for s in selected if s["county"] == county], key=lambda s:s["name"].lower())
            entries = [entry(s, cat) for s in group]
            ensure(leading*2 + 3 + len(entries[0])*leading)
            state["y"] -= 3
            x = margin + state["col"]*(cw+gap)
            c.setFont("Helvetica-Bold", 8.7)
            c.drawString(x, state["y"]-8.7, county.upper()+" COUNTY")
            state["y"] -= leading+1
            for rows in entries:
                before = (state["page"], state["col"])
                ensure(len(rows)*leading)
                x = margin + state["col"]*(cw+gap)
                if before != (state["page"], state["col"]):
                    c.setFont("Helvetica-Bold", 8.7)
                    c.drawString(x, state["y"]-8.7, county.upper()+" COUNTY (continued)")
                    state["y"] -= leading+1
                c.setFont("Helvetica", font)
                for line, val, _ in rows:
                    c.drawString(x+5, state["y"]-font, line)
                    if val:
                        c.drawRightString(x+cw, state["y"]-font, val)
                    state["y"] -= leading
        state["y"] -= 10

    notes = [
        "† Uses results from the system's wholesale water supplier.",
        "‡ Utah Dental Association, April 16, 2025; no measured result was available in the state data.",
        "* Elk Ridge Town's maximum of 10.30 ppm was measured in 2012. Its July 21, 2025 results at two other sources were 0 and 0.13 ppm.",
        "Water systems may also receive water from other suppliers. Not all sources supply water year-round or in the same quantity.",
    ]
    note_lines = []
    for n in notes:
        note_lines.extend(wrap(n, cw, "Helvetica", 7.8))
        note_lines.append("")
    ensure(len(note_lines)*9.6+4)
    x = margin + state["col"]*(cw+gap)
    c.setFont("Helvetica", 7.8)
    for line in note_lines:
        c.drawString(x, state["y"]-7.8, line)
        state["y"] -= 9.6
    footer(state["page"])
    c.save()
    return buf.getvalue()



def main() -> None:
    writer = PdfWriter()
    for page in PdfReader(BytesIO(water_pages())).pages:
        writer.add_page(page)
    writer.add_page(PdfReader(BytesIO(ada_page_bytes())).pages[0])
    writer.add_metadata({
        "/Title": "Utah Water Fluoride Levels and ADA Supplement Recommendations",
        "/Author": "Cascade Family Dental",
    })
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("wb") as handle:
        writer.write(handle)
    (ROOT / "site" / "images" / "WaterFluoridationLevelsUtah.pdf").write_bytes(OUTPUT.read_bytes())
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
