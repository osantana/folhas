from datetime import datetime

from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

from folhas import PACKAGE_DIR, settings, translator

# Canvas
#    ^
#  y |
#    |    x
#  0 +----->

FONT_NAME = "tgl-regular"
FONT_FILE = PACKAGE_DIR / "fonts" / "tgl-reg.ttf"
FONT_SIZE = 14

MARGIN_TOP = 10 * mm
MARGIN_RIGHT = 10 * mm
MARGIN_BOTTOM = 10 * mm
MARGIN_LEFT = 20 * mm

STAMP_WIDTH = 180 * mm
STAMP_HEIGHT = 40 * mm
ROW_HEIGHT = 10 * mm
NARROW_COLUMN = 40 * mm
WIDE_COLUMN = 90 * mm
PADDING = 3 * mm

BLANK_SHEET = "      /"
BLANK_SCALE = "      :"


def render(filename, title="", sheet="", scale=""):
    _ = translator()
    student = settings.student()
    pdfmetrics.registerFont(TTFont(FONT_NAME, str(FONT_FILE)))

    paper_width, paper_height = landscape(A4)
    page = canvas.Canvas(filename, pagesize=(paper_width, paper_height), pageCompression=1)
    page.translate(mm, mm)
    page.setStrokeColorRGB(0.85, 0.85, 0.85)
    page.setFillColorRGB(0.85, 0.85, 0.85)
    page.setLineWidth(0.2)

    top = paper_height - MARGIN_TOP
    right = paper_width - MARGIN_RIGHT
    bottom = MARGIN_BOTTOM
    left = MARGIN_LEFT
    stamp_left = right - STAMP_WIDTH
    narrow_left = right - NARROW_COLUMN
    wide_left = right - WIDE_COLUMN

    page.rect(left, bottom, right - left, top - bottom)
    page.rect(stamp_left, bottom, STAMP_WIDTH, STAMP_HEIGHT)
    for row in range(1, 4):
        page.line(stamp_left, bottom + row * ROW_HEIGHT, right, bottom + row * ROW_HEIGHT)
    page.line(narrow_left, bottom + 3 * ROW_HEIGHT, narrow_left, bottom)
    page.line(wide_left, bottom + ROW_HEIGHT, wide_left, bottom)

    today = datetime.now().strftime("%d/%m/%Y")
    fields = [
        (stamp_left, 3, _("Name"), student.name),
        (stamp_left, 2, _("Course"), student.course),
        (narrow_left, 2, _("Sheet"), sheet or BLANK_SHEET),
        (stamp_left, 1, _("Title"), title),
        (narrow_left, 1, _("Scale"), scale or BLANK_SCALE),
        (stamp_left, 0, _("Date"), today),
        (wide_left, 0, _("Approval"), ""),
        (narrow_left, 0, _("Student ID"), student.student_id),
    ]
    page.setFont(FONT_NAME, FONT_SIZE)
    for x, row, label, value in fields:
        text = f"{label}: {value}".rstrip().upper()
        page.drawString(x + PADDING, bottom + row * ROW_HEIGHT + PADDING, text)
    page.showPage()
    page.save()
