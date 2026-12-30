from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

MARGIN = 10 * mm
STEP = 5


def render(filename):
    page = canvas.Canvas(filename, pagesize=A4, pageCompression=1)
    page.translate(mm, mm)
    page.setStrokeColorRGB(0.9, 0.9, 0.9)
    page.setLineWidth(0.3)
    for offset in range(0, 195, STEP):
        page.line(MARGIN + offset * mm, MARGIN, MARGIN + offset * mm, 290 * mm)
    for offset in range(0, 285, STEP):
        page.line(MARGIN, MARGIN + offset * mm, 200 * mm, MARGIN + offset * mm)
    page.showPage()
    page.save()
