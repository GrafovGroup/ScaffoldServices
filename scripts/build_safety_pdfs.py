"""Regenerate both safety guides with ReportLab. The website serves the saved PDFs."""
from datetime import date
from io import BytesIO
from pathlib import Path
import sys
from xml.sax.saxutils import escape, quoteattr

import reportlab
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import (
    HRFlowable, KeepTogether, Paragraph, SimpleDocTemplate, Spacer,
    Table, TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scaffold_safety import REVIEWED, SECTIONS, SOURCES
from safety_guide import PDF_PATHS
from site_data import DIVISION_DISCLOSURE, DOMAIN, LANGUAGES, PAGES, PHONE_DISPLAY, PHONE_E164, ROUTES


TITLES = PAGES["safety"][0]
PUBLICATION_NAME = "ScaffoldServices.ca"
INK = colors.HexColor("#0b0b0b")
MUTED = colors.HexColor("#494a46")
ORANGE = colors.HexColor("#ff5a1f")
LINK = "#813411"
RULE = colors.HexColor("#c7c7c1")
MARGIN = 42
PAGE_WIDTH, PAGE_HEIGHT = letter
BODY_WIDTH = PAGE_WIDTH - 2 * MARGIN - 12  # SimpleDocTemplate's default frame has 6 pt padding.


def register_fonts():
    directory = Path(reportlab.__file__).resolve().parent / "fonts"
    pdfmetrics.registerFont(TTFont("Vera", directory / "Vera.ttf"))
    pdfmetrics.registerFont(TTFont("Vera-Bold", directory / "VeraBd.ttf"))


def style(name, font, size, leading, **kwargs):
    return ParagraphStyle(name, fontName=font, fontSize=size, leading=leading,
                          textColor=INK, allowWidows=0, allowOrphans=0, **kwargs)


TITLE = style("Title", "Vera-Bold", 27, 31, spaceAfter=9)
SECTION = style("Section", "Vera-Bold", 15, 18, spaceAfter=4, keepWithNext=True)
INTRO = style("Section intro", "Vera", 9.5, 13.3, spaceAfter=5, keepWithNext=True)
LABEL = style("Item label", "Vera-Bold", 9.3, 12.5)
BODY = style("Item text", "Vera", 9.6, 13.4)
SOURCE_TITLE = style("Source title", "Vera-Bold", 10.1, 13, spaceAfter=1)
SOURCE_URL = style("Source URL", "Vera", 8.8, 11)
SOURCE_NUMBER = style("Source number", "Vera-Bold", 10.2, 14)


def link(label, url):
    return f'<a href={quoteattr(url)} color="{LINK}"><u>{escape(label)}</u></a>'


def review_line(index):
    reviewed = date.fromisoformat(REVIEWED)
    months = ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
              "septembre", "octobre", "novembre", "décembre")
    if index == 1:
        return f"Révisé le {reviewed.day} {months[reviewed.month - 1]} {reviewed.year}"
    return f"Reviewed {reviewed:%B} {reviewed.day}, {reviewed.year}"


def draw_frame(canvas, doc, index):
    left = MARGIN + 6
    right = PAGE_WIDTH - left
    canvas.saveState()
    canvas.drawImage(str(ROOT / "public/assets/brand/crossbrace.png"), left, PAGE_HEIGHT - 60,
                     width=101, height=101 * 89 / 298, mask="auto")
    canvas.setFillColor(INK)
    canvas.setFont("Vera-Bold", 9)
    canvas.drawRightString(right, PAGE_HEIGHT - 41, PUBLICATION_NAME)
    canvas.linkURL(DOMAIN + ROUTES["home"][index], (right - 108, PAGE_HEIGHT - 45, right, PAGE_HEIGHT - 31))
    canvas.setFont("Vera", 8.6)
    canvas.setFillColor(MUTED)
    canvas.drawRightString(right, PAGE_HEIGHT - 55, review_line(index))
    canvas.setStrokeColor(RULE)
    canvas.line(left, PAGE_HEIGHT - 72, right, PAGE_HEIGHT - 72)
    canvas.line(left, 56, right, 56)
    canvas.setStrokeColor(ORANGE)
    canvas.setLineWidth(2)
    canvas.line(left, PAGE_HEIGHT - 72, left + 30, PAGE_HEIGHT - 72)
    canvas.setFillColor(INK)
    canvas.setFont("Vera", 8.2)
    canvas.drawString(left, 40, DIVISION_DISCLOSURE)
    canvas.drawRightString(right, 40, PHONE_DISPLAY)
    canvas.linkURL("tel:" + PHONE_E164, (right - 80, 36, right, 49))
    canvas.setFillColor(MUTED)
    route = ROUTES["safety"][index]
    printed_url = PUBLICATION_NAME + route
    canvas.drawString(left, 25, printed_url)
    canvas.linkURL(DOMAIN + route, (left, 22, left + pdfmetrics.stringWidth(printed_url, "Vera", 8.2), 34))
    canvas.drawRightString(right, 25, f"{doc.page}")
    canvas.restoreState()


def build_guide(index, path):
    numbers = {key: pos for pos, key in enumerate(SOURCES, 1)}
    story = [Paragraph(escape(TITLES[index]), TITLE)]
    for section in SECTIONS:
        heading = [Paragraph(escape(section["title"][index]), SECTION)]
        if section.get("intro"):
            heading.append(Paragraph(escape(section["intro"][index]), INTRO))
        data = [[heading, ""]]
        for label, body, references in section["items"]:
            links = " ".join(link(f"[{numbers[key]}]", SOURCES[key][1][index]) for key in references)
            data.append([Paragraph(escape(label[index]), LABEL),
                         Paragraph(f"{escape(body[index])}&#160;{links}", BODY)])
        table = Table(data, colWidths=(BODY_WIDTH * .28, BODY_WIDTH * .72), repeatRows=1, hAlign="LEFT")
        table.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (0, -1), 13),
            ("RIGHTPADDING", (1, 0), (1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 4.5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
            ("SPAN", (0, 0), (-1, 0)),
            ("TOPPADDING", (0, 0), (-1, 0), 0),
            ("LINEABOVE", (0, 1), (-1, -1), .4, RULE),
        ]))
        story.extend([table, Spacer(1, 10)])
    story.append(Paragraph(("Sources and references", "Sources et références")[index], SECTION))
    for key, (labels, urls) in SOURCES.items():
        label, url = labels[index], urls[index]
        source = Table([[Paragraph(f"{numbers[key]:02d}", SOURCE_NUMBER),
                         [Paragraph(escape(label), SOURCE_TITLE), Paragraph(link(url, url), SOURCE_URL)]]],
                       colWidths=(27, BODY_WIDTH - 27), hAlign="LEFT")
        source.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]))
        story.append(KeepTogether([HRFlowable(width="100%", thickness=.45, color=RULE), source]))

    buffer = BytesIO()
    language = tuple(LANGUAGES.values())[index]
    doc = SimpleDocTemplate(buffer, pagesize=letter, leftMargin=MARGIN, rightMargin=MARGIN,
                            topMargin=82, bottomMargin=62, title=TITLES[index], author=PUBLICATION_NAME,
                            subject=("Commercial scaffolding", "Échafaudages commerciaux")[index])
    def on_page(canvas, document):
        canvas.setCreator(PUBLICATION_NAME)
        canvas.setDateFormatter(lambda *_: f"D:{REVIEWED.replace('-', '')}")
        draw_frame(canvas, document, index)
    def canvas_maker(*args, **kwargs):
        return Canvas(*args, **dict(kwargs, invariant=True, lang=language))
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page, canvasmaker=canvas_maker)
    path.write_bytes(buffer.getvalue())


if __name__ == "__main__":
    register_fonts()
    for index, route in enumerate(PDF_PATHS):
        output = ROOT / "public" / route.lstrip("/")
        output.parent.mkdir(exist_ok=True)
        build_guide(index, output)
