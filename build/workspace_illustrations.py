"""Precise vector teaching frames; these are not application screenshots."""
from __future__ import annotations

from pathlib import Path

import fitz
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

WIDTH, HEIGHT = 1920, 1080
INK = "#202532"
MUTED = "#586170"
INDIGO = "#4051b5"
LINE = "#dfe3eb"
PAPER = "#ffffff"
BACKGROUND = "#f5f6fa"
SUBTLE = "#eceefa"


def fonts() -> None:
    font_dir = Path("/usr/share/fonts/truetype/dejavu")
    for name, file in (("Workspace", "DejaVuSans.ttf"),
                       ("WorkspaceBold", "DejaVuSans-Bold.ttf"),
                       ("WorkspaceMono", "DejaVuSansMono.ttf")):
        path = font_dir / file
        if not path.is_file():
            raise RuntimeError(f"Required readable teaching font missing: {path}")
        if name not in pdfmetrics.getRegisteredFontNames():
            pdfmetrics.registerFont(TTFont(name, str(path)))


def wrap(text: str, width: float, size: int, font: str) -> list[str]:
    lines = []
    line = ""
    for word in text.split():
        candidate = line + (" " if line else "") + word
        if pdfmetrics.stringWidth(candidate, font, size) > width and line:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines


class Frame:
    def __init__(self, path: Path):
        self.canvas = canvas.Canvas(str(path), pagesize=(WIDTH, HEIGHT))

    def rect(self, x, top, width, height, fill, border=None, radius=8):
        self.canvas.setFillColor(fill)
        self.canvas.setStrokeColor(border or fill)
        self.canvas.setLineWidth(1.5)
        self.canvas.roundRect(x, HEIGHT - top - height, width, height, radius,
                              fill=1, stroke=bool(border))

    def text(self, text, x, top, width, size=28, color=INK,
             bold=False, mono=False, max_height=None):
        font = "WorkspaceMono" if mono else "WorkspaceBold" if bold else "Workspace"
        lines = wrap(text, width, size, font)
        height = len(lines) * size * 1.4
        if max_height and height > max_height:
            raise ValueError(f"Illustration text overflows: {text}")
        self.canvas.setFont(font, size)
        self.canvas.setFillColor(color)
        for i, line in enumerate(lines):
            self.canvas.drawString(x, HEIGHT - top - size - i * size * 1.4, line)
        return height

    def line(self, x1, top1, x2, top2, color=LINE, width=2):
        self.canvas.setStrokeColor(color)
        self.canvas.setLineWidth(width)
        self.canvas.line(x1, HEIGHT - top1, x2, HEIGHT - top2)


def render_illustration(spec: dict, lesson_id: str, scene: dict,
                        total_scenes: int, destination: Path) -> Path:
    fonts()
    destination.mkdir(parents=True, exist_ok=True)
    pdf_path = destination / "illustration.pdf"
    frame = Frame(pdf_path)
    frame.rect(0, 0, WIDTH, HEIGHT, BACKGROUND, radius=0)
    frame.rect(0, 0, WIDTH, 90, PAPER, radius=0)
    frame.rect(80, 23, 86, 45, INDIGO, radius=6)
    frame.text("RCC", 92, 26, 70, 27, PAPER, bold=True)
    frame.text("RESEARCH WORKSPACE / LEARNING", 192, 30, 1000, 22, MUTED)
    frame.text(f"{lesson_id.split('-')[0]} / {scene['number']:02}", 1640, 28, 180, 25, INDIGO, bold=True)
    frame.line(0, 90, WIDTH, 90)
    frame.text(spec["headline"], 80, 130, 1760, 54, bold=True, max_height=160)
    frame.text(spec["lede"], 80, 245, 1760, 29, MUTED, max_height=88)
    kind = spec["kind"]
    if kind in {"cards", "pipeline", "compare"}:
        cards = spec["cards"]
        gap = 40 if kind == "pipeline" else 28
        card_width = (1760 - (len(cards) - 1) * gap) / len(cards)
        for i, card in enumerate(cards):
            x = 80 + i * (card_width + gap)
            frame.rect(x, 355, card_width, 540, PAPER, LINE)
            frame.rect(x + 28, 386, 58, 42, SUBTLE, radius=4)
            frame.text(f"{i + 1:02}", x + 37, 391, 48, 23, INDIGO, bold=True)
            title_height = frame.text(card[0], x + 28, 458, card_width - 56, 35, bold=True, max_height=110)
            body_top = 458 + title_height + 22
            body_height = frame.text(card[1], x + 28, body_top, card_width - 56, 29, INDIGO, max_height=140)
            if len(card) > 2:
                frame.text(card[2], x + 28, body_top + body_height + 24,
                           card_width - 56, 26, MUTED,
                           max_height=865 - (body_top + body_height + 24))
            if kind == "pipeline" and i < len(cards) - 1:
                midpoint = x + card_width + gap / 2
                frame.line(midpoint - 11, 626, midpoint + 10, 626, INDIGO, 3)
                frame.line(midpoint + 3, 619, midpoint + 10, 626, INDIGO, 3)
                frame.line(midpoint + 3, 633, midpoint + 10, 626, INDIGO, 3)
    elif kind == "code":
        frame.rect(80, 355, 1760, 287, PAPER, LINE)
        frame.text("COMMAND / WORKED EXAMPLE", 112, 378, 1600, 20, INDIGO, bold=True)
        for i, line in enumerate(spec["code"]):
            frame.text(line, 112, 435 + i * 53, 1696, 28, mono=True, max_height=45)
        cards = spec["cards"]
        width = (1760 - 56) / 3
        for i, card in enumerate(cards):
            x = 80 + i * (width + 28)
            frame.rect(x, 680, width, 215, PAPER, LINE)
            frame.text(card[0], x + 26, 704, width - 52, 27, INDIGO, bold=True, max_height=80)
            frame.text(card[1], x + 26, 782, width - 52, 25, MUTED, max_height=100)
    elif kind == "table":
        rows = spec["rows"]
        frame.rect(80, 355, 1760, 540, PAPER, LINE)
        frame.rect(80, 355, 1760, 84, SUBTLE, radius=0)
        columns = [80, 420, 940, 1840]
        for i, label in enumerate(spec["columns"]):
            frame.text(label, columns[i] + 24, 379,
                       columns[i + 1] - columns[i] - 48, 25, INDIGO, bold=True, max_height=45)
        row_height = 456 / len(rows)
        for n, row in enumerate(rows):
            top = 439 + n * row_height
            if n:
                frame.line(104, top, 1816, top)
            for i, value in enumerate(row):
                frame.text(value, columns[i] + 24, top + 23,
                           columns[i + 1] - columns[i] - 48, 26,
                           INK if i < 2 else MUTED, bold=(i == 0),
                           max_height=row_height - 40)
    else:
        raise ValueError(f"Unknown illustration layout: {kind}")
    frame.rect(80, 945, 1760, 5, LINE, radius=0)
    frame.rect(80, 945, 1760 * scene["number"] / total_scenes, 5, INDIGO, radius=0)
    frame.text("ILLUSTRATED PREVIEW · NARRATOR FOR REVIEW · NOT APPLICATION FOOTAGE",
               80, 985, 1500, 20, MUTED, bold=True)
    frame.text(f"{scene['number']} / {total_scenes}", 1710, 982, 130, 24, INDIGO, bold=True)
    frame.canvas.showPage()
    frame.canvas.save()
    png = destination / "frame.png"
    with fitz.open(pdf_path) as document:
        document[0].get_pixmap(matrix=fitz.Matrix(1, 1), alpha=False).save(png)
    return png
