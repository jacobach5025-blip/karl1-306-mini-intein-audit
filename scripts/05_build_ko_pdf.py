"""2026 #306 — KARL-1 12-aa N-intein · AF3 4종 20모델 · 73개 Acinetobacter 파지 스캔 감사논문 PDF 빌더 (ReportLab).

산출물:
  publish/karl1-306-mini-intein-audit/MANUSCRIPT_KO.pdf
  reports/2026-306-KARL1-12aa-N-intein-감사논문.pdf (동일 파일 복사)
"""
import os
import shutil

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)

UPDATE_TS = os.environ.get("KARL306_UPDATE_TS") or "2026-12-27 13:20 KST"
VERSION = "v1.0.0"
DATADATE = "2026-12-27"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))  # workspace root
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
PKG_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")
OUT_PDF = os.path.join(ROOT, "reports", "2026-306-KARL1-12aa-N-intein-감사논문.pdf")

for name, fn in [
    ("NotoSansKR", "NotoSansKR-Regular.ttf"),
    ("NotoSansKR-Medium", "NotoSansKR-Medium.ttf"),
    ("NotoSansKR-Bold", "NotoSansKR-Bold.ttf"),
    ("NotoSerifKR-Regular", "NotoSerifKR-Regular.ttf"),
    ("NotoSerifKR-SemiBold", "NotoSerifKR-SemiBold.ttf"),
    ("NotoSerifKR-Bold", "NotoSerifKR-Bold.ttf"),
    ("NotoSerifKR-Black", "NotoSerifKR-Black.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fn)))
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR-Regular")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
PANEL_WARM = HexColor("#FAF8F3")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


S = {}
S["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                           textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.15, leading=12.7,
                               textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.55, leading=11.3,
                         textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
S["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.2, leading=8.4,
                          textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                          firstLineIndent=-15, spaceAfter=1.3)
S["small"] = ParagraphStyle("small", fontName="NotoSansKR", fontSize=7.2, leading=10.7,
                            textColor=SLATE, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=3)
S["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                              textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
S["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.4, leading=8.9,
                           textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
S["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.15, leading=10.0,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
S["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h1plain"] = ParagraphStyle("H1plain", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                              textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.6, leading=15.8,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.1, alignment=TA_LEFT,
                         keepWithNext=1)
S["h3"] = ParagraphStyle("h3", fontName="NotoSansKR-Bold", fontSize=9.45, leading=12.8,
                         textColor=NAVY_SOFT, wordWrap="CJK", spaceBefore=4.0, spaceAfter=1.6, alignment=TA_LEFT,
                         keepWithNext=1)
S["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                           textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
S["cellc"] = ParagraphStyle("cellc", parent=S["cell"], alignment=TA_LEFT)
S["cellr"] = ParagraphStyle("cellr", parent=S["cell"], alignment=TA_RIGHT)
S["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=white, wordWrap="CJK", alignment=TA_LEFT)
S["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)
S["kpi_l"] = ParagraphStyle("kpi_l", fontName="NotoSansKR", fontSize=6.5, leading=9.0,
                            textColor=MUTED, alignment=TA_LEFT)
S["kpi_v"] = ParagraphStyle("kpi_v", fontName="NotoSansKR-Bold", fontSize=9.6, leading=12.6,
                            textColor=NAVY, alignment=TA_LEFT)
S["callout_t"] = ParagraphStyle("callout_t", fontName="NotoSansKR-Bold", fontSize=7.9, leading=10.8,
                                textColor=NAVY, alignment=TA_LEFT, spaceAfter=1.5)
S["callout_b"] = ParagraphStyle("callout_b", fontName="NotoSansKR", fontSize=7.35, leading=11.1,
                                textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK")


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, S[style])


def h1(num, title, need=330):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(260), Paragraph(f'<font color="#C8A45C">▍</font> {text}', S["h2"])]


def h3(text):
    return Paragraph(text, S["h3"])


def make_table(data, widths, header=True, first_bold=True, font_size=7.4, leading=10.5,
               aligns=None, zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.6):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = S["cellh"]
            elif j == 0 and first_bold:
                st = S["cellf"]
            else:
                st = S["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    if header:
        cmds.append(("LINEBELOW", (0, 0), (-1, 0), 0.9, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(CHART_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption}', S["figcap"]),
    ])


def callout(title, text, accent=GOLD, bg=HexColor("#F4F7FA")):
    inner = [[Paragraph(esc(title), S["callout_t"])], [Paragraph(text, S["callout_b"])]]
    t = Table(inner, colWidths=[CONTENT_W - 14], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 8),
    ]))
    return KeepTogether([Spacer(1, 2), t, Spacer(1, 7)])


def kpi_strip(items):
    cells = []
    for label, value in items:
        cells.append([Paragraph(esc(label), S["kpi_l"]), Paragraph(value, S["kpi_v"])])
    inner = [[c[0] for c in cells], [c[1] for c in cells]]
    n = len(items)
    t = Table(inner, colWidths=[CONTENT_W / n] * n, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PANEL),
        ("LINEABOVE", (0, 0), (-1, 0), 1.4, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.4, RULE),
        ("LINEAFTER", (0, 0), (-2, -1), 0.4, RULE_LIGHT),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 7),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return KeepTogether([t, Spacer(1, 8)])


TITLE_KO = "Claude Conjecture #306(KARL-1) 독립 감사"
SUBTITLE_KO = "12-aa N-intein × 130-aa C-intein · AF3 4종 20모델 벤치마크 · 73개 파지 삽입 자리 전수 스캔 · 선행 감사 0팀(검색된 공개 인덱스 범위)"


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 9)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.2)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 7.8)
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST)  |  버전 {VERSION}")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 500, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 6.9)
    c.drawCentredString(LM + 4 + 250, H - 119.5,
                        "CLAUDE CONJECTURE #306  ·  KARL-1  ·  12-AA N-INTEIN  ·  AF3 4 JOBS / 20 MODELS  ·  73 PHAGE GENOMES")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 22.8)
    c.drawString(LM + 2, H - 190, "Claude Conjecture #306 (KARL-1)")
    c.setFont("NotoSerifKR-Black", 20.4)
    c.drawString(LM + 2, H - 228, "독립 컴퓨테이션 감사 — 12-aa N-intein의")
    c.drawString(LM + 2, H - 262, "AF3 4종 20모델 구조 적합성 검증")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 7.3)
    c.drawString(LM + 4, H - 286,
                 "CLTPDTKVEILV × C-intein(130) + 조성 일치 스크램블 + 융합 142-aa 참조 + VidaL N16×C123 양성 대조 · 1,308 nt 오차 0 · +1 Cys 60/60")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 7.2)
    c.drawString(LM + 4, H - 303,
                 "— “N12는 융합형과 0.620 Å로 같은 HINT fold에 앉았다. 스크램블도 ipTM 0.74–0.77로 붙지만 촉매 거리가 6–9 Å 붕괴한다 · 스플라이싱은 미검증”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.7)
    c.drawString(LM + 4, H - 320,
                 "AF3 4잡(20모델, seed 30601–30604) · NC_049441.1 / MH713599.1 · 73개 Acinetobacter phage 게놈(≥120 kb) · InterPro cd00081 · PDB 6QAZ · 6VGV(양성 대조)")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 338, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 360, "핵심 수치 — KARL-1 12-aa N-intein × C-intein(130), AF3 4종 20모델", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 508, W - 2 * LM - 8, 118
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("1,308 nt in-frame", "오차 0", "36+3+879+390 = 436 codon\nNrdA codon 287 앞 · +1 Cys131", NAVY),
        ("N12 ipTM 0.94–0.95", "5/5", "PAE min 0.80 Å · N12 pLDDT 98.70–98.74\n촉매 거리 4.65–6.15 / 7.78–7.82 Å", GREEN),
        ("분리형 vs 융합형", "0.620 Å", "142-Cα Kabsch RMSD (25쌍 0.577–0.638)\n연결부 Met1 제외 0.340 Å", GOLD_DARK),
        ("스크램블 자기반증", "6–9 Å 붕괴", "ipTM 0.74–0.77로 같은 β-시트 도킹\n촉매 거리만 5/5 모델에서 붕괴", TERRA),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.5)
        c.drawString(cx + 7, py + ph - 20, nm)
        c.setFillColor(NAVY)
        c.setFont("NotoSerifKR-Bold", 15.0 if len(val) < 10 else 12.4)
        c.drawString(cx + 6, py + ph - 50, val)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 5.2)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 7, py + ph - 68 - k * 9, line)
        c.setFillColor(col)
        c.rect(cx + 7, py + 14, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 578, 2.2, 42, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 7.7)
    c.drawString(LM + 18, H - 550,
                 "“AF3는 12-aa N12 펩타이드를 HINT β-시트 가장자리에 β-strand로 얹어 Cys1을 촉매 자리로 데려왔다 — 융합 142-aa 참조와 0.620 Å.”")
    c.drawString(LM + 18, H - 565, "“그러나 조성 일치 스크램블도 ipTM 0.74–0.77로 같은 표면에 붙었다 — 6–9 Å 촉매 거리 붕괴만이 서열을 가렸다.”  — Ⅲ장")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.6)
    c.drawString(LM + 18, H - 580, "본 논문 Ⅲ장 결과 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 604, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 668, W - 2 * LM - 8, 54
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("12-aa N-intein 구조", "구조 적합성 통과", "ipTM 0.94–0.95 · 0.620 Å", GREEN),
        ("+1 Cys 보존", "60/60 (100 %)", "73개 중 motif 60개 · split 1개", GOLD_DARK),
        ("스크램블 대조", "같은 β-시트 도킹", "ipTM 0.74–0.77 · 촉매 거리만 6–9 Å 붕괴", TERRA),
        ("in vitro 스플라이싱", "미검증", "AF3 ≠ 촉매·결합 증명", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 7.2)
        c.drawString(cx + 8, vy + vh - 14, h)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.6)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.2)
        c.drawString(cx + 8, vy + 9, verdict)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-27 (KST)", LM + 4),
        ("작성일", "2026-12-27", LM + 118),
        ("업데이트", UPDATE_TS, LM + 192),
        ("버전", VERSION, LM + 382),
        ("작성", "길보다 (@gilboda1), Ph.D.", LM + 432),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.4)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 7.0 if lab != "작성" else 6.4)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 7.3)
    c.drawString(LM + 4, 89, "로컬 프리프린트 패키지(Preprint, 미투고 · DOI 미할당) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · 작성: 길보다(@gilboda1), Ph.D. · 의료 조언 아님")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 6.1)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀(검색된 공개 인덱스 범위) · 로컬 패키지(미투고)")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 6.0)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/01_analyze_af3_20models.py · scripts/phase1/analyze_survey.py로 재현 · AF3 출력은 Output Terms 적용 (좌표 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © 길보다")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.7)
    c.drawString(LM, H - 46, "Claude Conjecture #306(KARL-1) 독립 감사 — 12-aa N-intein · AF3 4종 20모델 · 73개 파지 스캔")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 6.0)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  로컬 패키지(미투고 · DOI 미할당)  ·  AF3 Terms 적용  ·  의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="길보다 (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #306(KARL-1) 독립 감사 — 12-aa N-intein × 130-aa C-intein AF3 4종 20모델 · 73개 Acinetobacter 파지 스캔 · 선행 감사 0팀",
                                 keywords="KARL-1; Acinetobacter phage; NrdA; split intein; 12-aa N-intein; HINT domain; Claude Conjecture 306; AlphaFold Server; VidaL; scramble; Kabsch RMSD",
                                 creator="길보다 (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ================= abstract + doc info =================
    st.append(Paragraph('<font name="NotoSansKR-Bold" size="8" color="#8C6A2C">ABSTRACT · 초록</font>',
                        ParagraphStyle("ab_label", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                       textColor=GOLD_DARK, spaceAfter=2)))
    st.append(Paragraph("초록", S["h1plain"]))
    st.append(Rule(64, 2.2, NAVY, 2, 9, "left"))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #306(버전 1, 2026-12-17)은 <i>Acinetobacter</i> 파지 <b>KARL-1</b>(<code>NC_049441.1</code> / <code>MH713599.1</code>, 166,560 bp)이 호기성 리보뉴클레오타이드 환원효소 큰 소단위 <b>NrdA</b>를 879-nt 갭으로 떨어진 두 유전자로 암호화하며, "
        "첫 유전자 끝에 <b>단 12잔기</b>(<code>CLTPDTKVEILV</code>)의 N-말단 split-intein 조각(N-intein)이 있다고 제안한다 — 자연에서 보고된 어떤 split intein(15 aa PolB16_OarG, 16 aa VidaL)보다 짧다. "
        "원문은 <b>1,308-nt in-frame 삽입</b>(NrdA codon 287 앞), 메타게놈 364 loci → 195그룹(188/195가 Cys1로 시작), Cys1 코돈의 보존(51개 치환 전부 synonymous), 정화 선택(C-intein dN/dS 0.13)을 보고한다.", "abstract"))
    st.append(P(
        "<b>방법.</b> <i>Phase 1(서열·좌석):</i> KARL-1 NrdA 삽입의 좌표 산술, 모티프·도메인(InterPro 사전계산), gp41-1(PDB 6QAZ) 전역 정렬, 그리고 <b>73개 완전 <i>Acinetobacter</i> 파지 게놈(≥120 kb, 중복 제거)</b>의 삽입 자리 모티프 전수 스캔을 재계산했다. "
        "<i>Phase 2(AlphaFold Server, AF3):</i> 작업 4건 × 모델 5개 = <b>20모델</b>(seed 30601–30604): (i) <b>본실험</b> — KARL-1 C-intein(130 aa) + N12 펩타이드; (ii) <b>음성 대조</b> — 같은 C-intein + 조성 동일 스크램블12(<code>LLTCVTVIDPEK</code>); "
        "(iii) <b>참조</b> — 단일 사슬 N12+C130 융합 142 aa; (iv) <b>양성 대조</b> — VidaL C-intein(123 aa) + VidaL N16(<code>CLPKEAVVQIRLTKKG</code>). "
        "모든 지표 — ipTM, pTM, 교차 PAE 최소, Cα pLDDT, 촉매 거리(Cys Cα–Asp Cα · Cys Sγ–His ND1 · Cys Cα–Asn Cα), 계면 접촉, 골격 H-bond 후보, β-extended 이면각, 5×5 Kabsch Cα RMSD — 를 원시 AF3 출력에서 Python으로 직접 재계산했다(<code>scripts/01_analyze_af3_20models.py</code>).", "abstract"))
    st.append(P(
        "<b>결과.</b> (1) <b>좌석 산술 — 오차 0.</b> 삽입은 <code>NC_049441.1</code> 41,811–43,118 = <b>1,308 nt = 36(N12) + 3(stop) + 879(gap) + 390(C-intein) = 436 codon</b>, NrdA codon 287 앞 in-frame; N12 <code>CLTPDTKVEILV</code>(Cys1 = TGC), +1 잔기 <b>Cys131</b>(TGT). "
        "73개 <i>Acinetobacter</i> 파지 게놈 중 <b>60/73</b>이 삽입 자리 모티프 <code>…CSQGGIRK…</code>를 가지며, <b>+1 잔기는 60/60에서 Cys</b>, 59개는 intact NrdA(56×803, 2×804, 1×750 aa), <b>split NrdA는 KARL-1 하나(1/73)</b>, 13개는 모티프 없음. "
        "가상 스플라이싱 산물 803 aa는 intact 동족체(UYL85993.1, OP585103)와 <b>796/803 = 99.1 %</b> 동일(indel 0). "
        "(2) <b>C-intein은 정통 HINT fold.</b> InterPro Hint <code>cd00081</code>(4–130), intein C-말단 splicing 영역 <code>IPR030934</code>(107–131); gp41-1과 33.0 % 동일성(115 정렬열), 촉매 5잔기 1:1 대응 — His63→His60, Asp107→Asp107, Thr123→Thr128, His124→His129, Asn125→Asn130. "
        "(3) <b>AF3 20모델.</b> <b>N12 본실험:</b> ipTM <b>0.94–0.95</b>(평균 0.942), pTM 0.92–0.93, 교차 PAE 최소 <b>0.80 Å(5/5)</b>, N12 pLDDT(Cα) <b>98.70–98.74</b>, 촉매 거리 <b>Cys1Cα–Asp107Cα 4.65–4.76 Å · Cys1Sγ–His60ND1 6.02–6.15 Å · Cys1Cα–Asn130Cα 7.78–7.82 Å</b>; 12/12 펩타이드 잔기 접촉(≤4.5 Å), 17–18 골격 N/O 쌍(≤3.5 Å), 8/10 β-extended. "
        "<b>융합 참조:</b> pTM 0.92–0.93, all-Cα pLDDT 97.20–97.29, N12 96.26–96.48; 거리 4.59–4.84 / 5.61–5.88 / 7.45–7.81 Å. "
        "<b>분리형 vs 융합형:</b> 142 Cα 5×5 <b>Kabsch RMSD 0.577–0.638 Å</b>(m0–m0 <b>0.620 Å</b>); 연결부 잔기(C-intein Met1, 6.20 Å)를 빼면 <b>0.340 Å</b>, 잔기별 평균 편차 0.313 Å. "
        "<b>VidaL 양성 대조:</b> ipTM 0.93, PAE 최소 0.79–0.80 Å, N16 pLDDT 97.19–97.24, 거리 4.75–4.94 / 5.97–6.26 / 6.78–7.32 Å. "
        "<b>스크램블 음성 대조 — 핵심 한계:</b> 조성 일치 스크램블도 같은 β-시트 가장자리에 높은 신뢰도로 도킹했다 — <b>ipTM 0.74–0.77</b>, pTM 0.87–0.89, PAE 최소 1.69–2.21 Å, 펩타이드 pLDDT 80.59–84.20, 접촉 10–11잔기, 골격 H-bond 후보 15–16 — "
        "그러나 Cys4는 Asp107 Cα에서 11.93–12.12 Å, His60 ND1에서 15.07–15.16 Å, Asn130 Cα에서 13.70–14.30 Å 떨어져 <b>촉매 기하가 6–9 Å 붕괴</b>한다(짝 Δ = −7.33, −9.02, −6.17 Å; 5/5). N12 − 스크램블: ipTM <b>+0.184</b>(5/5), PAE 최소 <b>−1.14 Å</b>(5/5), 펩타이드 pLDDT <b>+16.2</b>(5/5). "
        "(4) <b>선행 감사 원장.</b> Zenodo(36건 캐시): Sohail triage 언급 1건뿐; GitHub 0 repo; Europe PMC 0편; PostPrint는 triage 미러만; 일반 웹: triage 미러·Anthropic Exploration Grant 안내(<code>atomgrants.com</code>)·원문 페이지. <b>검색된 공개 인덱스 범위에서 선행 감사 0팀(우선권 주장 아님); X 미검색 [미확인].</b>", "abstract"))
    st.append(P(
        "<b>결론.</b> 12잔기 N-intein 가설은 <b>구조 적합성 검사(structural plausibility)를 통과</b>한다: AF3는 N12를 HINT β-시트를 완성하는 β-strand로 얹어, 공유결합 융합 142-aa 참조와 사실상 같은 자세(142 Cα 0.620 Å; 연결부 제외 0.340 Å)로 두었고, Cys1은 block-B His · block-F Asp · block-G Asn 촉매 장치가 기대하는 자리에 있다(거리는 융합 참조·VidaL 양성 대조와 같은 범위). "
        "그러나 이것은 <b>촉매·결합·스플라이싱의 증거가 아니다</b>: in vitro 스플라이싱은 미검증; 5모델은 한 seed로 독립 생물학적 반복이 아님; 스크램블 음성 대조도 ipTM 0.74–0.77로 같은 β-시트에 붙으므로 <b>신뢰도 지표·계면 접촉만으로는 서열 특이성을 세울 수 없고, 촉매 기하(6–9 Å)만이 N12를 스크램블과 가른다</b>; 원문의 집단유전학적 증거(195그룹·dN/dS·raw read)는 <b>[미확인]</b>. 결정적 다음 단계는 합성 N12 펩타이드 + C-intein–extein trans-splicing 실험(또는 co-expression + junction 펩타이드 targeted MS)이다.", "abstract"))
    st.append(Spacer(1, 2))
    st.append(P("<b>키워드:</b> KARL-1 · Acinetobacter phage · NrdA · 리보뉴클레오타이드 환원효소 · split intein · 12-aa N-intein · HINT 도메인 · Claude Conjecture #306 · "
                "AlphaFold Server · AlphaFold 3 · VidaL · 양성 대조 · 조성 일치 스크램블 · Kabsch RMSD · 촉매 삼중주", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #306(KARL-1) 독립 컴퓨테이션 감사 — 12-aa N-intein × 130-aa C-intein AF3 4종 20모델, 73개 Acinetobacter 파지 NrdA 삽입 자리 전수 스캔, 선행 감사 원장"],
        ["저자 · ORCID", "길보다 (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음"],
        ["상태", "로컬 preprint 패키지(미투고 · DOI 미할당) · 공개 GitHub push/Zenodo 없음"],
        ["<b>업데이트</b>", f"<b>업데이트: {UPDATE_TS}</b>"],
        ["데이터 기준일", "2026-12-27 (KST): AF3 4잡(20모델), NCBI RefSeq/GenBank(NC_049441.1/MH713599.1 + 73개 파지), InterPro 사전계산, RCSB PDB, UniProt/UniParc"],
        ["AF3 입력", "실행 4건: C-intein(130) + N12 <code>CLTPDTKVEILV</code> (30601) · C-intein(130) + 스크램블12 <code>LLTCVTVIDPEK</code> (30602) · 융합 N12+C130 142 aa (30603) · VidaL C123 + N16 <code>CLPKEAVVQIRLTKKG</code> (30604)"],
        ["라이선스", "코드 MIT · 문서·표·그림 CC BY 4.0 · AF3 파생 데이터는 AlphaFold Server Output Terms of Use"],
        ["정직성 고지", "검색된 공개 인덱스(Zenodo·GitHub·Europe PMC·PostPrint·캐시 웹, 2026-12-27)에서 #306 선행 감사 0팀 — 우선권 주장 아님(X 미검색). 195그룹·dN/dS·raw read 8건 [미확인]. in vitro 스플라이싱 미검증. 6VGV 결정좌표 직접 RMSD 미계산."],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.8, leading=9.0)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.0.0</b>", f"2026-12-27<br/><b>업데이트: {UPDATE_TS}</b>",
         "초판(로컬 전용 패키지, <code>publish/karl1-306-mini-intein-audit/</code>; 미투고 · DOI 미할당). Phase 1 재검증(1,308 nt 삽입 오차 0; 73개 파지 스캔 +1 Cys 60/60; C-intein HINT fold 정렬), "
         "AF3 4잡·20모델 원시 출력 전수 재계산(<code>scripts/01_analyze_af3_20models.py</code> → <code>results/af3_20model_table.csv/.json</code>, <code>af3_summary.json</code>, <code>verified_numbers.json</code>), "
         "그림 1–3(300 dpi PNG+PDF), 선행 감사 원장(표 4), 20모델 전체 표(표 A1), 주장별 판정(표 B1)."],
        ["—", f"<b>{UPDATE_TS}</b>",
         "문서 최종 업데이트 시각 — 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·본 버전 이력에 동일 기재. ORCID 0009-0007-7658-6561; AF3 4잡(20모델) 실행 명시."],
    ]
    st.append(table_block(2, "버전 이력", make_table(verhist, [40, 102, 361], font_size=6.8, leading=9.0)))

    # ================= Ⅰ. 서론 =================
    st.extend(h1("Ⅰ", "서론"))
    st.extend(h2("1.1 난제 #306이 주장하는 것"))
    st.append(P(
        "Claude Conjecture #306(Anthropic, 버전 1, 2026-12-17; <code>content_sha256 4f33d889…c633c</code>; status conjecture/Open; <code>conjectures.claude.com/genome-gazing/306</code>)의 제목은 "
        "«일부 파지 리보뉴클레오타이드 환원효소의 split intein은 N-말단 조각이 단 12잔기일 수 있다»이다[1]. 카드 문구는 «N-말단 intein 조각은 보통 ~100잔기인데, 파지 KARL-1에서 예측된 하나는 12잔기뿐으로 자연에서 보고된 어떤 것보다 짧다»이다. 주장은 다음 6가지다.", "body"))
    t_claims = [
        ["#", "난제 #306 주장", "원문이 댄 근거"],
        ["C1", "KARL-1은 호기성 RNR 큰 소단위 NrdA를 879-nt 갭으로 떨어진 두 유전자로 암호화; 첫 유전자 끝이 N-intein, 둘째 시작이 C-intein; Cys1 · block-B His · block-F · 말단 His–Asn 다음 +1 Cys.", "<code>MH713599</code> / <code>NC_049441</code>, <code>YP_009881478.1</code> / <code>YP_009881480.1</code>"],
        ["C2", "독립 4개 프로젝트의 상대 게놈 assembly가 같은 N-intein·같은 갭 길이·같은 C-intein 시작을 공유.", "ERR10789811(PRJEB40383), SRR22356103(PRJNA903810), SRR10769897(PRJNA591725), SRR35305817(PRJNA1321884)"],
        ["C3", "intein 없는 자매 파지 및 flanking ≥88 % 동일 공개 파지 36개(23종) 대비 <b>정확히 1,308 nt in-frame 삽입</b>; 첫 유전자 stop 12 codon 앞 시작 → 자연 최소(15잔기)보다 짧다.", "13개 sequencing run; 36개 게놈"],
        ["C4", "대규모 탐색 364 loci → <b>195그룹</b>(90 % identity), N-intein 12–20잔기; <b>188/195가 Cys1로 시작</b>(대조 7/19); Cys1 코돈 <b>51개 치환 전부 synonymous</b>, 다음 코돈은 102개 중 23개 nonsynonymous.", "JGI IMG/VR, ENA, INPHARED; 45개 C-intein query"],
        ["C5", "정화 선택: C-intein dN/dS <b>0.13</b>(16 loci, 95 % CI 0.09–0.21) vs 인접 효소 0.05; NrdA N-intein codon 2–12 dN/dS 0.15(전체 0.47, 불확실); <b>30 kb 이상 contig 58개에서 intact nrdA 없음</b>.", "Nei–Gojobori dN/dS, 16/8 loci"],
        ["C6", "raw read: 2개 run의 read 8개가 stop codon·C-intein 시작 codon을 덮으며 전부 split 지지(무 indel); 두 번째 NrdA locus는 뉴클레아제 유전자가 끼어 1,071-nt 갭 → 변이 파지에서 227 nt로 축소.", "SRR29250068, ERR15663686, SRR23702527 등"],
        ["한계", "원문이 스스로 명시한 한계: 스플라이싱 미검증; 스플라이스 없이 작동할 수도(Crona 2010, split NrdA); 12잔기는 너무 짧아 bind/fold 안 될 수도.", "원문 ref [8] 등"],
    ]
    st.append(table_block(3, "난제 #306의 핵심 주장(원문 요약)", make_table(t_claims, [26, 300, 177], font_size=6.6, leading=8.9)))

    st.extend(h2("1.2 이 감사의 범위와 선행 감사 원장(Novelty ledger)"))
    st.append(P(
        "이 패키지는 공개 데이터와 AlphaFold Server로 계산 가능한 좁은 질문만 다룬다: (i) 좌석 산술이 정확하고 +1 Cys가 효소의 보존 잔기인가? (ii) 130-aa C-intein이 정통 HINT fold와 촉매 장치를 갖추었는가? "
        "(iii) AF3는 12-aa N-펩타이드를 C-intein의 β-시트 위에 β-strand-보강 HINT 토폴로지로 얹는가 — 자연 16-aa N-intein 양성 대조(VidaL)와 조성 일치 스크램블 음성 대조, 그리고 공유결합 융합 참조에 비추어? "
        "촉매·결합·스플라이싱을 시험하지 않으며, 원문의 메타게놈 집단유전학을 재현하지 않는다.", "body"))
    st.append(P(
        "<b>선행 감사 원장(2026-12-27, 열거한 공개 인덱스 범위).</b> Zenodo(«Claude Conjectures/Conjecture» 캐시 36건 전수 + 주제어), GitHub 6개 검색식, Europe PMC 4개 검색식, PostPrint 스카우트 로그, 캐시 일반 웹을 확인했다. "
        "Zenodo에서 #306을 언급한 것은 <b>Sohail 2026-12-23 <code>10.5281/zenodo.25577643</code></b>(«Agentic Multimodal Triage…») 하나뿐이며, 저자 스스로 «prioritization aids and not evidence for or against any conjecture»라고 적었다(#306을 20개 중 1순위: conservation 91/100, plausibility 82/100; 후속 제안은 co-expression + splice-junction targeted MS). "
        "GitHub 0 repo, Europe PMC 0편, PostPrint는 이 triage 미러만, 일반 웹은 triage 미러·<code>atomgrants.com</code>의 Anthropic Exploration Grant 안내 페이지(현금 $120k + Claude credits $100k; 2026-12-17 접수 개시·2027-01 심사 개시 — 감사 아님)·원문 페이지뿐이다. "
        "X(트위터)는 미검색이다. <b>결론: 검색된 공개 인덱스 범위에서 선행 감사 0팀 — 우선권 주장이 아니다.</b>", "body"))
    t_prior = [
        ["소스", "검색(2026-12-27)", "#306 관련 발견", "판정"],
        ["<b>Zenodo</b>", "캐시 36건 전수 + 주제어", "Sohail 2026-12-23 <b>10.5281/zenodo.25577643</b> («Agentic Multimodal Triage…»)만 #306 언급; 저자 스스로 «evidence 아님» 명시(conservation 91/100·plausibility 82/100로 1순위, co-expression+MS 제안).", "감사 아님"],
        ["<b>GitHub</b>", "claude+conjecture+306, conjecture+306, KARL-1+intein, intein+306+conjecture, claude-conjectures+intein, split+intein+conjecture", "0 repositories", "<b>0팀</b>"],
        ["<b>Europe PMC</b>", "«KARL-1» AND intein (5, 무관); «KARL-1» AND «ribonucleotide reductase» (3, 무관); «short N-intein» (1 → Burton 2020 PNAS); «PolB16» AND intein (2 → Pasch 2023 등)", "KARL-1 intein 논문·프리프린트 0", "<b>0팀</b>"],
        ["<b>PostPrint</b>", "스카우트 로그(11:41)", "triage 미러(<code>postprint.net/sources/01a2a436-…</code>)만", "0팀"],
        ["<b>일반 웹(캐시)</b>", "«Claude Conjecture» 306 intein OR «KARL-1» «12-residue» N-intein", "① Sohail triage 미러(alphaXiv·PostPrint) ② <code>atomgrants.com</code> Anthropic Exploration Grant 안내 ③ 원문 페이지", "감사 아님"],
        ["<b>X(트위터)</b>", "미검색", "—", "<b>[미확인]</b>"],
    ]
    st.append(table_block(4, "선행 감사 원장 — 검색된 공개 인덱스 범위에서 0팀(우선권 주장 아님)", make_table(t_prior, [50, 128, 245, 80], font_size=6.5, leading=8.7)))

    # ================= Ⅱ. 방법 =================
    st.extend(h1("Ⅱ", "방법"))
    st.extend(h2("2.1 Phase 1 — 좌석 산술 · 도메인 · 73개 게놈 스캔"))
    st.append(P(
        "<b>게놈.</b> RefSeq <code>NC_049441.1</code>(= GenBank <code>MH713599.1</code>, <i>Acinetobacter</i> phage KARL-1, 166,560 bp, taxid 2301662; CDS 253개 — 원 게놈 보고[5]의 253 ORF와 일치)과 GenBank의 완전 <i>Acinetobacter</i> 파지 게놈 중 ≥120 kb 73개(중복 accession 제거). "
        "<b>좌석 산술.</b> <code>YP_009881478.1</code>(frag1) · <code>YP_009881480.1</code>(frag2) · 내부 갭 ORF <code>YP_009881479.1</code> · N-intein · stop · gap · C-intein · +1 codon의 1-based 좌표를 GenBank에서 추출; 가상 스플라이싱 산물(frag1 1–286 + frag2 131–647)을 intact 동족체와 BLOSUM62 전역 정렬; N12를 803-aa intact 동족체에 국소 탐색(best local BLOSUM62 score 17, 10-aa 부분일치 = 잡음). "
        "<b>도메인.</b> InterPro 사전계산 <code>A0A385IIF8</code>(frag2) · <code>A0A385IIG2</code>(frag1); 감사 당일 InterProScan/BLAST REST는 «temporarily blocked», CDD batch는 reCAPTCHA 차단이어서 사전계산 InterPro · RCSB 메타데이터 · 로컬 Biopython 정렬로 대체. gp41-1(PDB 6QAZ, 125 aa)은 BLOSUM62 전역 정렬. "
        "<b>파지 스캔.</b> 73개 게놈의 모든 CDS 번역에서 삽입 자리 모티프 <code>CSQGGIRK</code>를 찾아 intact(양쪽 ≥120 aa; 59개) · split(KARL-1 2유전자 배치; 1개) · 모티프 없음(13개)으로 분류; 20-aa 문맥 <code>p[i-5:i+15]</code>와 <b>+1 잔기</b> <code>p[i+5]</code>를 집계(<code>scripts/phase1/analyze_survey.py</code> → <code>results/phase1_survey_summary.json</code>).", "body"))
    st.append(P(
        "<b>짧은 N-intein 맥락(Phase 1 기록).</b> PA5oct jumbo phage(<code>NC_071039.1</code>, 286,783 bp)은 split UvsX-유사 재조합효소에 <b>17-aa N-intein</b>(<code>CLPETAKVKIRLSKKQS</code>; C-intein 128 aa; +1 Ser)을 가진다 — 이어 붙인 359-aa 가상 단백질은 T4 UvsX(<code>P04529</code>)와 32.3 % 동일. 원문의 «기타 기록» <code>A0A6J5L144</code>/<code>A0A6J5NUF0</code>는 UniProt에서 inactive이며, UniParc(<code>UPI0014632733</code> 396 aa; <code>UPI00146465E2</code> 392 aa) 서열이 <code>…SSHN|TGVGKSL…</code>(intein 말단 HN + +1 Thr가 Walker-A P-loop 직전)로 끝난다. 재감사 대상이 아닌 맥락으로 보고한다.", "body"))

    st.extend(h2("2.2 AlphaFold Server 작업 설계 (4종 20모델)"))
    st.append(P(
        "모든 작업은 <code>alphafoldserver</code> dialect v3, <code>useStructureTemplate: true</code>, seed 1개, <b>작업당 모델 5개</b>(AF3 기본)로 실행했다. 제출된 <code>*_job_request.json</code>과 <code>inputs/af3_*.json</code>의 이름·seed·사슬 서열·길이가 4/4 일치함을 스크립트가 확인했다(<code>results/verified_numbers.json → job_checks</code>).", "body"))
    t_runs = [
        ["키", "AF3 작업 이름", "사슬 A", "사슬 B", "잔기 합", "seed", "역할"],
        ["<b>N12</b>", "<code>KARL1_Cintein130_<br/>_N12peptide</code>", "KARL-1 C-intein 1–130 (<code>MQTKVIEIKD…VLTHN</code>)", "N12 <code>CLTPDTKVEILV</code> (12 aa, Cys1)", "142", "30601", "<b>본실험</b>"],
        ["<b>SCR</b>", "<code>KARL1_Cintein130_<br/>_N12scramble</code>", "같은 C-intein 1–130", "스크램블 <code>LLTCVTVIDPEK</code> (Cys는 4번; 조성 동일 C1 L2 T2 P1 D1 K1 V2 E1 I1; MW 1,330.6 Da; pI 4.37)", "142", "30602", "<b>조성 일치 음성 대조</b>"],
        ["<b>FUSED</b>", "<code>KARL1_intein_fused_142aa</code>", "단일 사슬 N12+C-intein 142 aa (<code>CLTPDTKVEILV</code> + C-intein)", "—", "142", "30603", "<b>융합 참조</b>"],
        ["<b>VIDAL</b>", "<code>VidaL_Cintein123__N16peptide</code>", "VidaL C-intein 1–123 (PDB 6VGV pos 20–142, native Asn123 복원)", "VidaL N16 <code>CLPKEAVVQIRLTKKG</code> (PDB 6VGV pos 4–19, native Cys1 복원)", "139", "30604", "<b>양성 대조</b>"],
    ]
    st.append(table_block(5, "AF3 작업 4종(각 5모델, 총 20모델)", make_table(t_runs, [32, 102, 112, 132, 34, 28, 64], font_size=6.2, leading=8.4)))
    st.append(P(
        "비고: (i) VidaL 서열은 PDB <code>6VGV</code>(VidaL intein, 145 aa = <code>ESG</code>+intein+<code>SGK</code> C-extein; 결정 구조는 C4A·N142A 변이체)에서 활성 native Cys1·Asn123을 복원한 것. (ii) 융합체 142 aa는 인공 단일 사슬 구조 참조일 뿐이며, 연결부(Val12–Met13 펩타이드 결합)는 분리형 복합체에 없다. (iii) N12·VIDAL은 A=C-intein, B=펩타이드 2사슬이고 FUSED는 단일 사슬이다. (iv) <b>AF3 원시 출력(mmCIF·full_data·MSA)은 Output Terms에 따라 패키지에 재배포하지 않는다.</b>", "note"))

    st.extend(h2("2.3 20모델 전수 재계산 정의"))
    st.append(P(
        "<b>신뢰도.</b> <code>iptm</code> · <code>ptm</code> · <code>ranking_score</code> · <code>has_clash</code> · <code>fraction_disordered</code>는 <code>summary_confidences_*.json</code>에서 그대로 읽음(단일 사슬 FUSED는 ipTM 없음). "
        "<b>교차 PAE 최소</b> = <code>chain_pair_pae_min</code>의 비대각 두 값(A→B, B→A) 중 최소; FUSED 단량체는 참고용으로 사슬 내 PAE 최소(대각, 0.76 Å)만 기재. "
        "<b>pLDDT</b> = Cα 원자(mmCIF <code>B_iso_or_equiv</code>) 평균: 펩타이드 pLDDT는 N12/스크램블 12 aa, VidaL N16, 또는 융합체 1–12잔기; all pLDDT는 모델 전체 잔기. "
        "<b>촉매 거리(Å)</b>: Cys Cα–Asp Cα(block F), Cys Sγ–His ND1(block B), Cys Cα–Asn Cα(block G, C-말단 HN). Cys는 N12 Cys1 / 스크램블 Cys4 / 융합 Cys1 / VidaL N16 Cys1; His·Asp·Asn은 KARL-1 His60/Asp107/Asn130(융합 His72/Asp119/Asn142), VidaL His61/Asp104/Asn123. "
        "<b>계면</b>(2사슬): 최소 중원자 거리; C-intein과 ≤4.5 Å인 펩타이드 잔기 수; 접촉 C-intein 잔기 수; 펩타이드–C-intein 골격 N/O 쌍 ≤3.5 Å(H-bond 후보) 수. "
        "<b>β-extended</b>: 내부 펩타이드 잔기 중 −160° ≤ φ ≤ −50° 및 100° ≤ ψ ≤ 180°(mmCIF 이면각). "
        "<b>Kabsch Cα RMSD</b>: SVD 최적 중첩(반사 제외) — 5×5 행렬(내부: 142/142/139/142 Cα; N12 vs FUSED는 142 짝지은 Cα: B 1–12→융합 1–12, A 1–130→융합 13–142), 130-Cα C-intein·12-Cα N12 하위 행렬, 잔기별 Cα 편차(N12 m0 vs FUSED m0)와 25쌍 평균/최대 포락선. "
        "<b>6VGV 결정좌표와의 직접 RMSD/오버레이는 이 패키지에서 계산하지 않았다</b>(6VGV 원본 좌표 파일을 로컬에 보관하지 않았고 외부 접속 없이 로컬 빌드만 했다). VidaL 비교는 AF3 예측(seed 30604)의 내부 기하이며, AF3 template-hit 파일상 VidaL의 펩타이드 사슬(B)은 6VGV를 템플릿으로 사용했고 C-intein(A)은 7CFV, N12의 B 사슬은 5NHX, 스크램블 B 사슬은 7A4A를 사용했다 — 양성 대조는 템플릿 정보가 있는 비대칭 대조다.", "body"))
    st.append(P("<b>소프트웨어.</b> Python 3.12 · numpy 2.5.4 · pandas 3.1.2 · matplotlib 3.11.2 · Biopython 1.89 · ReportLab 5.1.0 · PyMuPDF 2.1. 재현 명령은 Ⅵ장.", "note"))

    # ================= Ⅲ. 결과 =================
    st.extend(h1("Ⅲ", "결과"))
    st.extend(h2("3.1 1,308-nt 삽입은 오차 0으로 정확하다 (그림 2A)"))
    t_locus = [
        ["요소", "좌표 (NC_049441.1, 1-based)", "길이", "내용"],
        ["<code>YP_009881478.1</code> (frag1, NrdA N-반쪽)", "40,953–41,849 (+)", "897 nt = 298 aa + TAA", "286-aa N-extein + <b>12-aa N-intein</b>"],
        ["→ <b>N-intein</b>", "<b>41,811–41,846</b>", "36 nt (codon 287–298)", "<code>CLTPDTKVEILV</code>; <b>Cys1 코돈 TGC</b>"],
        ["→ stop", "41,847–41,849", "3 nt", "<code>TAA</code>"],
        ["갭", "41,850–42,728", "<b>879 nt</b>", "내부 ORF <code>YP_009881479.1</code> (41,849–42,748, 299 aa, <b>DUF7487</b>, PF24308, IPR055910; 뉴클레아제 아님)"],
        ["<code>YP_009881480.1</code> (frag2, NrdA C-반쪽)", "42,729–44,672 (+)", "1,944 nt = 647 aa + TAA", "<b>130-aa C-intein</b> + 517-aa C-extein"],
        ["→ <b>C-intein</b>", "<b>42,729–43,118</b>", "390 nt (codon 1–130)", "<code>M1</code> … <code>H129-N130</code>"],
        ["→ <b>+1</b>", "43,119–43,121", "3 nt", "<b>TGT = Cys131</b> (<code>CSQGGIRKGSATCYW…</code>)"],
        ["<b>삽입 전체</b>", "<b>41,811–43,118</b>", "<b>1,308 nt</b>", "36 + 3 + 879 + 390 = 1,308 = <b>436 codon</b>, NrdA codon 287 앞 in-frame"],
    ]
    st.append(table_block(6, "KARL-1 NrdA locus 좌표와 1,308-nt 산술 (NC_049441.1 = MH713599.1, 166,560 bp)", make_table(t_locus, [92, 96, 82, 233], font_size=6.6, leading=8.9)))
    st.append(P(
        "• <b>원문 대비 오차 0 nt:</b> 1,308 = 12 codon(N-intein) + stop 1 + gap 293 codon + 130 codon(C-intein) — stop과 갭 ORF가 모두 in-frame이어서 삽입 전체 길이가 3의 배수다. "
        "• <b>가상 스플라이싱 산물</b> = frag1[1–286] + frag2[131–647] = <b>803 aa</b>, intact 동족체 <code>UYL85993.1</code>(OP585103)와 <b>796/803(99.1 %)</b> 동일, indel 0. N12는 그 803-aa 단백질 안에 상동 서열이 없다(best local BLOSUM62 score 17) — 즉 N12는 ortholog 구간이 아니라 삽입물이다. "
        "• N12 물성: 12 aa, MW 1,330.6 Da, pI 4.37, pH 7 전하 −1.25, His 없음, 소수성 5개(L/V/I/L/V).", "body"))

    st.extend(h2("3.2 73개 Acinetobacter 파지 전수 스캔: +1 Cys 60/60 (그림 2B–C)"))
    t_surv = [
        ["분류", "게놈 수", "내용"],
        ["삽입 자리 모티프 <code>CSQGGIRK</code> 보유", "<b>60 / 73</b>", "59 intact + 1 split"],
        ["→ <b>+1 잔기 = Cys</b>", "<b>60 / 60</b>", "다른 잔기 없음"],
        ["→ intact NrdA 길이", "59", "56×803 aa, 2×804 aa, 1×750 aa"],
        ["→ <b>split NrdA</b>", "<b>1</b>", "KARL-1 하나뿐 (<code>MH713599</code>, <code>AXY82679.1</code>)"],
        ["삽입 자리 모티프 없음", "13", "다른 RNR형 또는 해당 없음"],
        ["+1 20-aa 문맥", "7종", "33× <code>AAVHSCSQGGIRKGSATAYW</code>; 19× <code>…GSATCYW</code>; 3× <code>…SATMYW</code>; 2× <code>TGVHSCSQGG…</code>; 1× <code>SAVHCCSQGG…</code>; 1× <code>VLTHNCSQGG…</code>(KARL-1); 1× <code>…GSATTYW</code>"],
    ]
    st.append(table_block(7, "73개 완전 Acinetobacter 파지 게놈(≥120 kb, 중복 제거) 삽입 자리 스캔", make_table(t_surv, [130, 50, 323], font_size=6.6, leading=8.9)))
    st.append(P(
        "+1 Cys는 split 배치에만 있는 것이 아니라 모티프가 있는 모든 게놈(60/60)에서 보존된 intact NrdA의 Cys287이다. +1 양쪽 문맥은 intact NrdA에서 <code>…VHS|C|SQGGIRKGS…</code>, KARL-1 연결부에서 <code>…VLTHN|C|SQGGIRKGS…</code>로 보존된다. "
        "<b>한계:</b> 이 73개 배양 파지 게놈은 원문의 메타게놈 195그룹 데이터셋이 아니며, 원문 C2가 든 SRA 상대 assembly 4건은 확인하지 않았다 <b>[미확인]</b>.", "body"))
    st.append(figure_block(1, "fig2_karl1_locus_and_phage_survey.png",
                           "KARL-1 NrdA locus(1,308-nt in-frame 삽입 = 36+3+879+390, 436 codon) 및 73개 Acinetobacter 파지 게놈 전수 스캔(+1 Cys 60/60, split NrdA는 KARL-1 하나). "
                           "(A) 좌표 도식과 가상 803-aa 스플라이싱 산물, (B) 73개 게놈 waffle(59 intact · 1 split · 13 모티프 없음), (C) +1 20-aa 문맥 7종과 빈도(+1 = 6번째 열 Cys). "
                           "출처: NC_049441.1/MH713599.1, GenBank 73개 게놈; <code>scripts/phase1/analyze_survey.py</code>.", width=CONTENT_W))

    st.extend(h2("3.3 C-intein은 촉매 장치가 완비된 정통 HINT fold"))
    st.append(P(
        "• <b>InterPro</b>(<code>A0A385IIF8</code>, frag2): Hint 도메인 <code>cd00081</code>(4–130), <code>IPR036844</code>(4–131), <code>G3DSA:2.170.16.10</code>(1–126), <b>intein C-말단 splicing 영역 <code>IPR030934</code>(107–131)</b>, <code>TIGR01443</code>(107–131); NrdA 도메인 <code>IPR000788</code>·<code>PF02867</code>(130–626), <code>IPR039718</code>(129–562). frag1(<code>A0A385IIG2</code>)은 ATP-cone <code>IPR005144</code>(1–90), <code>PF00317</code>(137–214), <code>PF02867</code>(218–286), <code>IPR039718</code>(1–285)이며 <b>Hint/Intein 히트 없음</b> — 12-aa N-intein은 도메인 검출 한계 이하이다(원문 한계와 부합). "
        "• <b>gp41-1 정렬</b>(PDB 6QAZ, 125 aa, 1.02 Å): 115 정렬열, <b>33.0 % 동일성</b>; 촉매 잔기 <b>1:1 대응</b> — gp41-1 <b>His63 → KARL-1 His60</b>(block B), <b>Asp107 → Asp107</b>(block F), <b>Thr123 → Thr128</b>, <b>His124 → His129</b>, <b>Asn125 → Asn130</b>(block G). KARL-1 C-intein His는 40, 60, 114, 129(말단 HN). "
        "• 결국 130-aa C-intein은 block B/F/G 잔기가 올바른 순서로 있는 정통 HINT/split-intein fold이다.", "body"))

    st.extend(h2("3.4 AF3 4종 20모델 벤치마크 (그림 1, 그림 3A; 표 8–9)"))
    t_af3 = [
        ["지표", "N12 본실험 (30601)", "FUSED 참조 (30603)", "VIDAL 양성 대조 (30604)", "SCR 음성 대조 (30602)"],
        ["ipTM", "<b>0.94–0.95</b> (평균 0.942)", "— (단량체)", "0.93 (5/5)", "<b>0.74–0.77</b> (평균 0.758)"],
        ["pTM", "0.92–0.93", "0.92–0.93", "0.92–0.93", "0.87–0.89"],
        ["교차 PAE 최소 (Å)", "<b>0.80</b> (5/5)", "— (사슬 내 0.76)", "0.79–0.80", "1.69–2.21"],
        ["펩타이드 pLDDT (Cα 평균)", "<b>98.70–98.74</b>", "96.26–96.48 (1–12)", "97.19–97.24", "80.59–84.20"],
        ["C-intein pLDDT (Cα 평균)", "98.40–98.46", "97.27–97.37 (13–142)", "98.50–98.56", "96.03–96.64"],
        ["전체 pLDDT (Cα 평균)", "98.42–98.48", "97.20–97.29", "98.35–98.40", "94.72–95.59"],
        ["<b>Cys Cα – Asp Cα (Å)</b>", "<b>4.65–4.76</b>", "4.59–4.84", "4.75–4.94", "<b>11.93–12.12</b>"],
        ["<b>Cys Sγ – His ND1 (Å)</b>", "<b>6.02–6.15</b>", "5.61–5.88", "5.97–6.26", "<b>15.07–15.16</b>"],
        ["<b>Cys Cα – Asn Cα (Å)</b>", "<b>7.78–7.82</b>", "7.45–7.81", "6.78–7.32", "<b>13.70–14.30</b>"],
        ["계면 최소 중원자 거리 (Å)", "2.57–2.64", "—", "2.57–2.75", "2.27–2.62"],
        ["접촉 펩타이드 잔기 (≤4.5 Å)", "<b>12 / 12</b>", "—", "15 / 16 (1–15)", "10–11 / 12"],
        ["펩타이드–C-intein 골격 H-bond 후보 (≤3.5 Å)", "17–18", "—", "22–23", "15–16"],
        ["β-extended 내부 잔기", "8/10", "8/10", "12/14", "7/10"],
        ["사슬 내 Cα RMSD (m0 대비, Å)", "0.117–0.219", "0.067–0.122", "0.103–0.176", "0.129–0.250"],
        ["ranking_score · has_clash", "1.00–1.01 · 0.0", "0.92–0.93 · 0.0", "1.03 · 0.0", "0.83–0.86 · 0.0"],
    ]
    st.extend(table_split(8, "AF3 4종 20모델 요약(각 seed 5모델의 범위; <code>scripts/01_analyze_af3_20models.py</code> 재계산)",
                          make_table(t_af3, [112, 96, 100, 100, 95], font_size=6.4, leading=8.6)))
    st.append(P(
        "<b>N12 본실험 — 구조 서명 전체.</b> 5모델 모두에서 AF3는 12-aa N12 펩타이드를 C-intein 표면에 β-like 신장 형태(내부 8/10 β-extended; 골격 N/O 쌍 17–18; 12/12 잔기 접촉, C-intein 33잔기 접촉; 최소 중원자 거리 2.57–2.64 Å)로 얹고, ipTM 0.94–0.95, PAE 최소 0.80 Å, 펩타이드 pLDDT 98.70–98.74를 준다. "
        "촉매 기하는 HINT 활성 자리로 기대되는 범위다: Cys1Cα–Asp107Cα 4.65–4.76 Å, Cys1Sγ–His60ND1 6.02–6.15 Å, Cys1Cα–Asn130Cα 7.78–7.82 Å, 5모델이 촘촘히 모임(사슬 내 RMSD 0.117–0.219 Å). "
        "<b>융합 참조·VidaL 양성 대조.</b> 142-aa 융합체는 pTM 0.92–0.93, all-Cα pLDDT 97.20–97.29(N12 구간 96.26–96.48), 거리 4.59–4.84 / 5.61–5.88 / 7.45–7.81 Å로 docked N12와 사실상 같은 활성 자리 기하를 보인다. "
        "자연 16-aa VidaL 대조(C123+N16)도 같은 패턴(ipTM 0.93, PAE 0.79–0.80 Å, N16 pLDDT 97.19–97.24, 15/16 접촉, H-bond 22–23, 거리 4.75–4.94 / 5.97–6.26 / 6.78–7.32 Å)이다.", "body"))
    st.append(P(
        "<b>스크램블 음성 대조 — 높은 신뢰도, 붕괴한 촉매 기하.</b> 조성 일치 스크램블12(<code>LLTCVTVIDPEK</code>; N12와 조성·MW·pI 동일, Cys가 1번이 아닌 4번)도 <b>같은 C-intein β-시트 가장자리에 도킹</b>한다: ipTM <b>0.74–0.77</b>, pTM 0.87–0.89, PAE 최소 1.69–2.21 Å, 펩타이드 pLDDT 80.59–84.20, 접촉 10–11잔기, 골격 H-bond 후보 15–16, 7/10 β-extended. "
        "즉 AF3는 이 빈 HINT β-시트를 12-mer라면 서열과 크게 무관하게 채운다 — <b>높은 ipTM·계면 접촉은 서열 특이성의 증거가 아니다.</b> 스크램블에서 무너지는 것은 촉매 기하다: Cys4 Cα는 Asp107 Cα에서 <b>11.93–12.12 Å</b>, Sγ는 His60 ND1에서 <b>15.07–15.16 Å</b>, Cα는 Asn130 Cα에서 <b>13.70–14.30 Å</b> — 모든 모델에서 N12보다 6–9 Å 멀다.", "body"))
    t_pair = [
        ["지표", "N12 − SCR 평균 Δ", "모델별 범위", "N12 − VIDAL 평균 Δ"],
        ["ipTM", "<b>+0.184</b>", "+0.17 ~ +0.20 (5/5 높음)", "+0.012 (5/5 높음)"],
        ["pTM", "+0.042", "+0.03 ~ +0.05", "−0.002"],
        ["교차 PAE 최소 (Å)", "<b>−1.14</b>", "−0.89 ~ −1.41 (5/5 낮음)", "+0.006"],
        ["펩타이드 pLDDT (Cα)", "<b>+16.16</b>", "+14.54 ~ +18.11", "+1.51"],
        ["C-intein pLDDT (Cα)", "+2.09", "+1.82 ~ +2.37", "−0.12"],
        ["Cys Cα – Asp Cα (Å)", "<b>−7.33</b>", "−7.17 ~ −7.47 (5/5)", "−0.16 (N12가 작음)"],
        ["Cys Sγ – His ND1 (Å)", "<b>−9.02</b>", "−8.94 ~ −9.10 (5/5)", "−0.01 (무차이)"],
        ["Cys Cα – Asn Cα (Å)", "<b>−6.17</b>", "−5.90 ~ −6.52 (5/5)", "+0.69 (N12가 큼)"],
        ["펩타이드–C-intein 골격 H-bond 후보", "+1.8", "+1 ~ +3", "−5.0"],
    ]
    st.append(table_block(9, "짝 비교: N12 − 스크램블(5쌍) 및 N12 − VidaL(5쌍). 기술적 지표 — 한 seed/job 안의 n/5는 독립 반복이 아님", make_table(t_pair, [132, 100, 155, 116], font_size=6.6, leading=8.9)))
    st.append(figure_block(2, "fig1_af3_4run_20model_benchmark.png",
                           "AF3 4종 20모델 벤치마크(N12 · FUSED · VIDAL · 스크램블). (A) ipTM, (B) 펩타이드 pLDDT(Cα 평균), (C) 교차 PAE 최소(Å), (D–F) 촉매 거리 3종(Cys Cα–Asp Cα; Cys Sγ–His ND1; Cys Cα–Asn Cα). "
                           "점 = 모델 1개(작업당 5모델; 한 seed로 독립 반복 아님), 막대 = 평균. FUSED는 단일 사슬 단량체로 ipTM·교차 PAE 없음(사슬 내 PAE 최소 0.76 Å).", width=CONTENT_W))

    st.extend(h2("3.5 분리형 N12 복합체 vs 융합 142-aa 참조: 142 Cα 0.620 Å (그림 3B–C)"))
    t_kab = [
        ["비교", "범위 (Å)", "비고"],
        ["N12 작업 내 5×5 (142 Cα)", "0.117–0.219", "촘촘한 형태 수렴"],
        ["FUSED 작업 내 5×5 (142 Cα)", "0.067–0.122", ""],
        ["VIDAL 작업 내 5×5 (139 Cα)", "0.103–0.176", ""],
        ["SCR 작업 내 5×5 (142 Cα)", "0.129–0.250", ""],
        ["<b>N12 vs FUSED 5×5 (142 짝지은 Cα)</b>", "<b>0.577–0.638</b>", "<b>m0–m0 = 0.620</b>"],
        ["→ C-intein만 (130 Cα)", "0.582–0.646", ""],
        ["→ N12 펩타이드만 (12 Cα)", "0.335–0.430", ""],
        ["N12 m0 vs FUSED m0 잔기별 편차", "평균 0.313; 최대 6.195 (res 13)", "res 13 제외 <b>0.340</b>; res 11–15 제외 0.297"],
    ]
    st.append(table_block(10, "Cα Kabsch RMSD 요약(Å)", make_table(t_kab, [160, 130, 213], font_size=6.6, leading=8.9)))
    st.append(P(
        "docked 분리형 복합체와 공유결합 융합 142-aa 참조는 구조적으로 같은 물체다: 25개 N12×FUSED 모델 쌍 전부가 142 Cα에서 0.577–0.638 Å(m0–m0 0.620 Å)로 중첩된다. "
        "유일하게 큰 국소 차이는 연결부 자체다: 융합체 13번 잔기(= C-intein Met1; 융합 사슬에서는 N12 Val12와 펩타이드 결합, 분리형에서는 자유 N-말단)가 <b>6.20 Å</b> 벗어나고, 이웃 Val12(1.42 Å)·Gln14(0.99 Å)·Thr15(0.82 Å)가 뒤따른다. "
        "13번을 제외한 141 Cα RMSD는 <b>0.340 Å</b>(11–15번 제외 0.297 Å)이며, 연결부(13–15번) 밖에서 가장 큰 편차는 융합 res 80 = 1.29 Å, res 62 = 0.77 Å, res 63 = 0.77 Å이고 나머지 잔기는 모두 <0.8 Å이다.", "body"))
    st.append(figure_block(3, "fig3_catalytic_triad_geometry_and_rmsd.png",
                           "촉매 삼중주 기하와 분리형–융합형 구조 합치. (A) Cys1–Asp–His–Asn 거리 분포(4종 × 5모델), (B) 분리형 N12 m0 vs 융합 m0 잔기별 Cα 편차(142 Cα, Kabsch 중첩 후; 25쌍 평균·최대 포락선; 연결부 res 13 = C-intein Met1 6.20 Å), "
                           "(C) N12(분리형) 5모델 × FUSED 5모델 142-Cα Kabsch RMSD 5×5 행렬(0.577–0.638 Å; m0–m0 0.620 Å).", width=CONTENT_W))

    st.extend(h2("3.6 템플릿 사용 기록 — 양성 대조의 비대칭성(한계)"))
    st.append(P(
        "AF3 출력의 <code>templates/*query_to_hit.json</code>과 template CIF를 확인하면: <b>VidaL</b> 작업은 펩타이드(B) 사슬에 <b>6VGV</b>, C-intein(A) 사슬에 7CFV를 템플릿으로 사용했다. <b>N12</b>는 B 사슬 5NHX · A 사슬 1DQ3/6QAZ/2LWY; <b>스크램블</b>은 B 사슬 7A4A · A 사슬 1DQ3/6QAZ/2LWY; <b>FUSED</b>는 6QAZ/1DQ3/6Y75. "
        "즉 VidaL 양성 대조는 펩타이드 자리에 실제 결정구조 템플릿이 있어 «AF3가 템플릿 없이 짧은 펩타이드를 도킹시킬 수 있는가»를 대칭적으로 검정하지 못한다. 이 사실을 한계로 명기하며, N12 도킹의 독립 증거력은 촉매 기하와 보존된 Cys1에만 기댄다.", "body"))

    # ================= Ⅳ. 고찰 =================
    st.extend(h1("Ⅳ", "고찰"))
    st.extend(h2("4.1 이 계산이 지지하는 것"))
    st.append(P(
        "1. <b>좌석 산술은 정확하고 내적으로 일관된다.</b> 1,308 nt = 36 + 3 + 879 + 390, codon 287 앞 in-frame; 가상 스플라이싱 산물 803 aa는 intact 동족체와 99.1 %(796/803) 동일; +1 Cys는 보존된 Cys287(60/60); C-intein은 gp41-1 촉매 잔기 1:1 대응을 갖는 정통 HINT fold. "
        "2. <b>AF3는 12잔기 N-intein의 구조 적합성을 지지한다.</b> 12-aa 펩타이드를 HINT β-시트의 β-strand 보강으로 얹어 Cys1과 block-B His · block-F Asp · block-G Asn 기하 사이를 잇는 자세를 만들며, 이는 융합 142-aa 참조와 0.620 Å(연결부 제외 0.340 Å), 자연 VidaL 16-aa N-intein 양성 대조(촉매 거리 모두 ~1–1.5 Å 이내)와 맞는다. "
        "3. <b>반증 가능한 예측.</b> ① <i>trans-splicing</i>: 합성 N12(<code>CLTPDTKVEILV</code>) + 정제 C-intein–extein(예: C-intein–SGK–GFP 또는 C-intein + 짧은 C-extein)이 연결 펩타이드 <code>…KNAAVHS|CSQGGIRKGS…</code>를 만들고(targeted LC-MS/MS), 스크램블12는 못 만들어야 한다; frag1+frag2 co-expression + junction 펩타이드 MS도 직교 판독이다. "
        "② <i>촉매 변이</i>: N12 C1A/C1S, C-intein H60A/D107A/N130A가 splicing을 없애야 하고, 12-aa 펩타이드 단독은 안정적으로 접히지 않아야 한다(CD/NMR). "
        "③ <i>AF3 신뢰도 격차는 특이성 판독이 아니다</i>: 스크램블 대조가 비인지 12-mer로 같은 표면에서 ipTM 0.74–0.77을 받았으므로, 서열 특이성 검정은 촉매 기하 또는 기능으로 해야 한다. "
        "4. <b>지지하지 않는 것:</b> 촉매·결합·스플라이싱·«intein이 증명됐다»는 어떤 주장도. AF3는 extein·보조인자·물·화학 단계가 없는 정적 구조 적합성 예측이며, FUSED 작업은 ipTM이 아예 없고 5모델은 한 seed로 생물학적 반복이 아니다.", "body"))

    st.extend(h2("4.2 증거로서 실패하는 것 — 자기반증"))
    st.append(P(
        "• <b>스크램블 음성 대조도 같은 β-시트 가장자리에 도킹</b>(접촉 10–11, 골격 H-bond 15–16, 7/10 β-extended)하며 ipTM 0.74–0.77, 펩타이드 pLDDT 80.6–84.2를 받는다. 이는 12-aa N-intein을 AF3 신뢰도만으로 지지하려는 어떤 논거도 반박한다 — <b>촉매 기하만이 N12를 스크램블과 가른다(5/5 모델에서 6–9 Å 붕괴)</b>. 우리의 긍정 주장은 촉매 기하 비교와 +1 Cys 보존으로만 한정된다. "
        "• <b>VidaL 양성 대조는 템플릿 정보가 있다</b>(펩타이드 사슬이 6VGV를 템플릿으로 사용). 대칭적 눈가림 대조가 아니다. "
        "• <b>6VGV 실험 좌표와의 직접 오버레이/RMSD는 계산하지 않았다</b>(§2.3): VidaL 수치는 AF3 예측(seed 30604)이며, KARL-1 N12 기하와의 일치는 예측-대-예측 비교다.", "body"))

    st.extend(h2("4.3 관련 선행 연구와 맥락"))
    st.append(P(
        "• <b>자연 초단 N-intein.</b> VidaL 16 aa(PDB 6VGV/6VGW, 1.65/1.51 Å; Burton 등 2020 [2]); PolB16_OarG 15 aa(PDB 8CPN/8CPO, 1.85/2.60 Å; Pasch 등 2023 [3]); 엔지니어링된 S1 split intein 10–12 aa(Lin 등 2013 [6])는 짧은 합성 N 조각이 허용됨을 보이지만 자연 사례가 아니다. 자연 12-aa N-intein은 자연 최소(15 → 12)를 3잔기 갱신한다. "
        "• <b>비-splicing split NrdA.</b> Crona 등 2010 [7]의 splice 없는 두 반쪽 조립 — «decayed intein / split enzyme» 대안 가설은 splice가 실증되기 전까지 유효하다. "
        "• <b>다른 short-N 사례.</b> PA5oct의 UvsX-유사 재조합효소 17-aa N-intein; Walker-A P-loop 앞 <code>…HN|TGVGKS…</code>를 가진 <code>A0A6J5L144</code>/<code>A0A6J5NUF0</code> UniParc 기록(Phase 1 맥락). "
        "• <b>#306 선행 독립 작업.</b> 검색된 공개 인덱스에 없음; 유일한 관련 기록은 Sohail의 비증거적 triage [4]의 co-expression + splice-junction MS 제안뿐이며, 이는 우리 권고와 일치한다.", "body"))

    # ================= Ⅴ. 한계 =================
    st.extend(h1("Ⅴ", "한계와 자기반증"))
    t_lim = [
        ["#", "한계 · 자기반증"],
        ["1", "<b>스크램블 음성 대조도 HINT β-시트에 ipTM 0.74–0.77로 들어온다</b>(pTM 0.87–0.89, 펩타이드 pLDDT 80.59–84.20, 접촉 10–11, 골격 H-bond 15–16). AF3는 이 β-시트 가장자리에 12-mer라면 서열 특이성 없이 붙인다; N12와 스크램블을 가르는 양은 <b>촉매 기하 6–9 Å 붕괴</b>뿐이다(Cys Cα–Asp Cα 11.93–12.12 vs 4.65–4.76 Å; Sγ–ND1 15.07–15.16 vs 6.02–6.15 Å; Cα–Asn Cα 13.70–14.30 vs 7.78–7.82 Å; 5/5). ipTM만 근거로 한 어떤 진술도 철회한다."],
        ["2", "<b>in vitro 스플라이싱 활성은 미검증.</b> AF3는 구조 적합성 예측이지 촉매·결합 증명이 아니다; 습식 실험을 하지 않았다. 12-aa N-intein이 130-aa C-intein과 실제로 trans-splice하는가라는 핵심 화학 질문은 열려 있다."],
        ["3", "<b>작업당 5모델은 독립 생물학적 반복이 아니다</b> — 작업당 seed 1개(30601–30604); 사슬 내 Cα RMSD 0.067–0.250 Å은 형태 수렴이지 통계적 독립성이 아니다. 모든 «5/5» 계수는 한 seed 안의 기술이다."],
        ["4", "<b>원문의 집단유전학적 증거는 재계산 불가 [미확인]:</b> 195그룹·188/195 Cys1(메타게놈 assembly·그룹 목록 비공개), Cys1 코돈 치환 계수(51 synonymous), N-intein codon 2–12·C-intein dN/dS(0.13 / 0.15), split 지지 raw read 8건, SRA 상대 assembly 4건(ERR10789811, SRR22356103, SRR10769897, SRR35305817)을 재분석하지 않았다. 73개 배양 파지는 모티프 양성 60개 중 split이 KARL-1 하나뿐이어서 메타게놈 195그룹 주장을 확증도 반증도 하지 않는다."],
        ["5", "<b>«0팀»은 우선권 주장이 아니라 검색된 공개 인덱스 범위의 진술이다.</b> 2026-12-27 검색: Zenodo 36건 캐시·GitHub·Europe PMC·PostPrint·캐시 일반 웹. X(트위터) 미검색 [미확인]. Sohail의 Zenodo triage(10.5281/zenodo.25577643)는 #306을 언급하나 저자 스스로 증거가 아니라고 명시."],
        ["6", "<b>6VGV 비교는 직접 구조 오버레이가 아니다.</b> 6VGV 결정좌표와의 RMSD를 계산하지 않았고, 비교는 AF3-VidaL(seed 30604) vs AF3-KARL-1이다. 게다가 AF3 template-hit 기록상 VidaL 펩타이드 사슬은 6VGV(및 C-intein 7CFV)를 템플릿으로 사용한 반면 N12 펩타이드는 intein 템플릿이 없었다(B 사슬 5NHX) — 양성 대조는 템플릿 정보가 있는 비대칭 대조다."],
        ["7", "<b>기타 모델링 한계.</b> 정적 단일 프레임 AF3는 extein·보조인자·물·이온·pH·화학 단계가 없다; AF3는 ΔΔG·결합 친화도를 보고하지 않는다; 융합체는 인공 단일 사슬로 연결부 잔기가 분리형과 6.20 Å 다르다; 2사슬 vs 단일 사슬의 pLDDT·ipTM 보정이 다르다(융합 단량체는 ipTM 없음)."],
        ["8", "<b>Phase 1 도구 한계.</b> NCBI BLASTP(C-intein vs PDB)는 감사 마감 시점에 WAITING(RID K10N458F014); EBI BLAST/InterProScan REST «temporarily blocked»; CDD batch reCAPTCHA 차단 → InterPro 사전계산·RCSB 메타데이터·GenBank·로컬 Biopython 정렬로 대체했다."],
    ]
    st.append(make_table(t_lim, [18, 485], font_size=6.7, leading=9.15, pad_lr=3.4))
    st.append(Spacer(1, 6))

    # ================= Ⅵ. 데이터·코드 =================
    st.extend(h1("Ⅵ", "데이터·코드 가용성과 재현"))
    st.append(P(
        "◦ 패키지 <code>publish/karl1-306-mini-intein-audit/</code>: <code>MANUSCRIPT.md</code>, <code>MANUSCRIPT_KO.pdf</code>, <code>README.md</code>, <code>CITATION.cff</code>, <code>NOTICE.md</code>, <code>LICENSE</code>(MIT), <code>LICENSE-DATA</code>(CC BY 4.0), <code>terms_of_use.md</code>, <code>inputs/</code>, <code>scripts/</code>, <code>results/</code>, <code>figures/</code>. "
        "◦ <b>입력</b>: AF3 job-request JSON 4종(seed 30601–30604), <code>KARL1_intein306_sequences_verified.fasta</code>(11 서열), <code>KARL1_intein306_sequence_metadata.json</code>, <code>README_inputs.md</code>. "
        "◦ <b>결과</b>: <code>results/af3_20model_table.csv</code>·<code>.json</code>(20행 + 5×5 Kabsch + 잔기별 편차), <code>af3_summary.json</code>, <code>verified_numbers.json</code>(두 표 SHA-256 + job 검증), <code>phase1_survey_summary.json</code>, <code>phase1_locus_verification.json</code>. "
        "◦ <b>원시 AF3 출력은 재배포하지 않는다</b>(AlphaFold Server Output Terms of Use); 스크립트 기본 경로는 <code>../../../research/intein-306</code>(<code>--af3-root</code>로 변경).", "body"))
    st.append(P(
        "<b>재현 명령</b><br/>"
        "<font name=\"NotoSansKR\">cd publish/karl1-306-mini-intein-audit<br/>"
        "python3 scripts/00_verify_phase1_locus.py<br/>"
        "python3 scripts/01_analyze_af3_20models.py<br/>"
        "python3 scripts/02_make_fig1_af3_benchmark.py<br/>"
        "python3 scripts/03_make_fig2_locus_and_survey.py<br/>"
        "python3 scripts/04_make_fig3_catalytic_geometry_rmsd.py<br/>"
        "python3 scripts/05_build_ko_pdf.py</font>", "note"))

    # ================= Ⅶ. 참고문헌 =================
    st.extend(h1("Ⅶ", "참고문헌"))
    refs = [
        "Anthropic. <i>Claude Conjectures — Conjecture #306: Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues.</i> Version 1, 17 December 2026, status conjecture/Open. <font color='#2C4360'>https://conjectures.claude.com/genome-gazing/306</font> (content_sha256 4f33d889…c633c).",
        "Burton, A.J., Haugbro, M., Parisi, E. & Muir, T.W. Live-cell protein engineering with an ultra-short split intein. <i>Proc. Natl. Acad. Sci. USA</i> <b>117</b>, 12041–12049 (2020). doi:10.1073/pnas.2003613117. PDB 6VGV (1.65 Å) / 6VGW (1.51 Å), VidaL intein, 145 residues.",
        "Pasch, P. et al. <i>Chem. Sci.</i> (2023) — PolB16_OarG intein with a 15-aa N-intein; PDB 8CPN (1.85 Å) / 8CPO (2.60 Å).",
        "Sohail. <i>Agentic Multimodal Triage…</i> Zenodo, 2026-12-23. doi:10.5281/zenodo.25577643 (prioritisation triage; «not evidence for or against any conjecture»).",
        "Jansen, C. et al. <i>Acinetobacter</i> phage KARL-1 genome. <i>Sci. Rep.</i> (2018) — GenBank MH713599.1 / RefSeq NC_049441.1 (166,560 bp; 253 ORFs).",
        "Lin, T.-Y. et al. (2013) — engineered 10–12-residue S1 split inteins (as cited in [1], ref. 5).",
        "Crona, M. et al. Split NrdA halves that assemble without splicing. <i>Nucleic Acids Res.</i> (2010) (as cited in [1], ref. 8).",
        "Dassa, B. et al. (2009) — split intein with a free-standing nuclease (as cited in [1], ref. 9).",
        "PDB 6QAZ — crystal structure of the gp41-1 intein (1.02 Å, 125 aa); catalytic-residue alignment reference.",
        "PDB 7CFV — solution NMR structure of the <i>Spirulina platensis</i> DnaX mini-intein (137 aa); PDB 4QFQ — Npu DnaE split intein (2.04 Å).",
        "<i>Acinetobacter</i> phage PA5oct, GenBank NC_071039.1 (286,783 bp); proteins YP_010678938.1, YP_010678939.1, YP_010678940.1 (17-aa N-intein UvsX-like split recombinase; Phase 1 context).",
        "UniParc UPI0014632733, UPI00146465E2; historical UniProt entries A0A6J5L144, A0A6J5NUF0 (inactive; uncultured Caudovirales phage; Phase 1 context).",
        "Google DeepMind / Isomorphic Labs. AlphaFold Server Output Terms of Use. <font color='#2C4360'>https://alphafoldserver.com/output-terms</font> (included as terms_of_use.md).",
        "InterPro precomputed records A0A385IIF8 (frag2; Hint cd00081, IPR030934) and A0A385IIG2 (frag1; no Hint hit).",
    ]
    for i, r in enumerate(refs, 1):
        st.append(Paragraph(f"[{i}]  {r}", S["ref"]))
    st.append(Spacer(1, 8))

    # ================= 부록 A : per-model table =================
    st.append(PageBreak())
    st.extend(h1("부록 A", "20모델 전체 표 (AF3 4종 × 5모델)"))
    st.append(P("모든 값은 원시 AF3 출력에서 재계산(<code>results/af3_20model_table.csv</code>). N12 = C-intein(130)+N12 펩타이드(30601); SCR = +스크램블12(30602); FUSED = N12+C130 142 aa(30603); VIDAL = VidaL C123+N16(30604). "
                "거리 단위 Å; pLDDT = Cα 평균; 접촉 = C-intein과 ≤4.5 Å인 펩타이드 잔기 수; HB = 펩타이드–C-intein 골격 N/O 쌍 ≤3.5 Å; β = β-extended 내부 잔기; RMSD(m0) = 같은 작업 m0 대비 142-Cα(VIDAL 139-Cα) Kabsch RMSD; RMSD(F0) = FUSED m0 대비 142-Cα RMSD.", "note"))
    rows = [
        ["Run", "m", "ipTM", "pTM", "PAE min", "펩타이드 pLDDT", "Cα–Asp", "Sγ–His", "Cα–Asn", "접촉", "HB", "β", "RMSD(m0)", "RMSD(F0)"],
        ["N12", "0", "0.95", "0.93", "0.80", "98.72", "4.68", "6.15", "7.80", "12", "17", "8/10", "0.000", "0.620"],
        ["N12", "1", "0.94", "0.92", "0.80", "98.74", "4.66", "6.12", "7.78", "12", "17", "8/10", "0.117", "0.588"],
        ["N12", "2", "0.94", "0.92", "0.80", "98.72", "4.76", "6.02", "7.82", "12", "17", "8/10", "0.180", "0.622"],
        ["N12", "3", "0.94", "0.92", "0.80", "98.71", "4.71", "6.13", "7.80", "12", "18", "8/10", "0.158", "0.599"],
        ["N12", "4", "0.94", "0.92", "0.80", "98.70", "4.65", "6.04", "7.80", "12", "18", "8/10", "0.124", "0.591"],
        ["SCR", "0", "0.77", "0.88", "1.91", "83.60", "11.99", "15.16", "13.76", "10", "16", "7/10", "0.000", "—"],
        ["SCR", "1", "0.77", "0.89", "1.69", "84.20", "12.02", "15.11", "14.30", "11", "16", "7/10", "0.250", "—"],
        ["SCR", "2", "0.77", "0.88", "1.75", "83.00", "11.93", "15.12", "14.22", "11", "16", "7/10", "0.234", "—"],
        ["SCR", "3", "0.74", "0.88", "2.14", "81.40", "12.03", "15.07", "13.70", "11", "15", "7/10", "0.243", "—"],
        ["SCR", "4", "0.74", "0.87", "2.21", "80.59", "12.12", "15.11", "13.87", "10", "15", "7/10", "0.210", "—"],
        ["FUSED", "0", "—", "0.93", "— (0.76w)", "96.48", "4.78", "5.85", "7.81", "—", "—", "8/10", "0.000", "0.620"],
        ["FUSED", "1", "—", "0.92", "— (0.76w)", "96.26", "4.77", "5.88", "7.75", "—", "—", "8/10", "0.067", "0.610"],
        ["FUSED", "2", "—", "0.92", "— (0.76w)", "96.42", "4.84", "5.83", "7.63", "—", "—", "8/10", "0.100", "0.631"],
        ["FUSED", "3", "—", "0.92", "— (0.76w)", "96.47", "4.59", "5.86", "7.45", "—", "—", "8/10", "0.110", "0.635"],
        ["FUSED", "4", "—", "0.92", "— (0.76w)", "96.36", "4.68", "5.61", "7.63", "—", "—", "8/10", "0.106", "0.621"],
        ["VIDAL", "0", "0.93", "0.93", "0.79", "97.24", "4.75", "6.06", "7.05", "15", "22", "12/14", "0.000", "—"],
        ["VIDAL", "1", "0.93", "0.93", "0.79", "97.19", "4.83", "5.97", "7.07", "15", "22", "12/14", "0.117", "—"],
        ["VIDAL", "2", "0.93", "0.92", "0.80", "97.21", "4.83", "6.01", "6.78", "15", "23", "12/14", "0.150", "—"],
        ["VIDAL", "3", "0.93", "0.92", "0.79", "97.21", "4.94", "6.20", "7.31", "15", "22", "12/14", "0.111", "—"],
        ["VIDAL", "4", "0.93", "0.92", "0.80", "97.20", "4.89", "6.26", "7.32", "15", "23", "12/14", "0.167", "—"],
    ]
    st.append(table_block("A1", "AF3 20모델 전체 표 (원시 출력에서 재계산)", make_table(rows, [34, 14, 28, 28, 48, 58, 38, 38, 38, 26, 20, 32, 49, 46], font_size=6.2, leading=8.3)))

    # ================= 부록 B : verdict =================
    st.extend(h1("부록 B", "주장별 판정"))
    t_verdict = [
        ["주장 [1]", "이 패키지가 시험한 것", "결과", "판정"],
        ["C1: 879-nt 갭 두 유전자, Cys1 → His–Asn → +1 Cys", "GenBank 좌표 산술, InterPro, gp41-1 정렬", "879-nt 갭; 12-aa N-intein CLTPDTKVEILV Cys1; C-intein M1…H129-N130; +1 Cys131; Hint cd00081; 촉매 1:1 대응", "<b>확인</b>"],
        ["C2: SRA 상대 assembly 4건이 같은 N-intein 공유", "미확인", "SRA run 재분석 안 함", "<b>[미확인]</b>"],
        ["C3: 정확히 1,308 nt in-frame 삽입; 자연 최소 15 aa보다 짧음", "1,308 nt 재계산; 문헌 목록", "1,308 nt = 36+3+879+390, 오차 0; 자연 최소 15 aa(PolB16)·16 aa(VidaL); 12 < 15", "<b>확인</b>(산술)"],
        ["C4: 195그룹, 188/195 Cys1, Cys1 치환 51개 전부 synonymous", "재현 불가; 대안으로 73개 게놈 스캔", "배양 파지 73개: 모티프 양성 60/60에서 +1 Cys; split은 KARL-1 하나; 195그룹 통계는 재현 불가", "<b>[미확인]</b>; +1 Cys는 60/60 지지"],
        ["C5: C-intein dN/dS 0.13, N-intein 0.15, 58 contig에 intact nrdA 없음", "재현 불가", "배양 파지 73개 중 59개 intact NrdA", "<b>[미확인]</b>; 배양 파지 방향은 시험 안 함"],
        ["C6: raw read 8건 split 지지; 두 번째 NrdA locus", "재현 불가", "—", "<b>[미확인]</b>"],
        ["원문의 열린 질문: 12-aa N-intein이 접히고 붙고 splice하는가?", "AF3 4종 20모델 벤치마크", "N12 도킹: ipTM 0.94–0.95, 융합형과 0.620 Å, 촉매 거리 4.65–6.15 / 7.78–7.82 Å; 스크램블도 도킹(ipTM 0.74–0.77)하나 촉매 기하 6–9 Å 붕괴", "<b>구조 적합성 있음</b>; 촉매·스플라이싱은 <b>미검증</b>"],
    ]
    st.append(table_block("B1", "주장별 판정 요약", make_table(t_verdict, [112, 100, 212, 79], font_size=6.5, leading=8.8)))

    # ================= 부록 C : glossary =================
    st.extend(h1("부록 C", "용어"))
    gloss = [
        ["용어", "정의"],
        ["N-intein / C-intein", "split intein의 N-말단·C-말단 조각. KARL-1 N-intein 12 aa <code>CLTPDTKVEILV</code> (Cys1), C-intein 130 aa <code>M1…H129-N130</code>."],
        ["HINT 도메인", "Hedgehog/Intein 도메인; split intein C-단편이 접히는 β-시트-보강 fold. InterPro cd00081 (4–130), IPR030934 (107–131)."],
        ["촉매 5잔기", "gp41-1 His63/Asp107/Thr123/His124/Asn125 → KARL-1 C-intein His60/Asp107/Thr128/His129/Asn130 (1:1 정렬)."],
        ["+1 Cys131", "C-intein C-말단 HN 다음 첫 C-extein 잔기(43,119–43,121 TGT) = intact NrdA의 보존 Cys287. 73개 게놈의 모티프 양성 60/60에서 Cys."],
        ["AF3 / ipTM / pTM / PAE / pLDDT", "AlphaFold Server(AlphaFold 3); 계면 신뢰도 / 전체 신뢰도 / 예측 정렬 오차(Å) / 잔기 신뢰도(Cα 평균). 고신뢰 ipTM>0.8, pLDDT>70."],
        ["교차 PAE 최소", "<code>chain_pair_pae_min</code> 비대각(A→B, B→A) 최소값; 낮을수록 좋음. 단일 사슬 FUSED는 없음(사슬 내 0.76 Å만 참고)."],
        ["촉매 삼중 거리 3종", "Cys Cα–Asp Cα (block F) · Cys Sγ–His ND1 (block B) · Cys Cα–Asn Cα (block G, C-말단 HN)."],
        ["N12 / 스크램블12", "N12 = <code>CLTPDTKVEILV</code> (Cys1, His 없음, MW 1,330.6 Da, pI 4.37). 스크램블 = <code>LLTCVTVIDPEK</code> (조성 동일 C1 L2 T2 P1 D1 K1 V2 E1 I1; Cys는 4번; seed 306)."],
        ["융합 142 aa", "<code>CLTPDTKVEILV</code> + C-intein(130 aa) 단일 사슬. 연결부 Val12–Met13가 분리형에는 없는 인공 참조."],
        ["VidaL (양성 대조)", "자연 16-aa N-intein(<code>CLPKEAVVQIRLTKKG</code>) + 123-aa C-intein; PDB 6VGV/6VGW (Burton 2020 PNAS)."],
        ["Kabsch RMSD", "SVD 최적 강체 중첩(반사 제외) 후 Cα 좌표 RMSD. N12 vs FUSED 142 짝지은 Cα 5×5 = 0.577–0.638 Å (m0–m0 0.620 Å)."],
        ["β-extended 잔기", "내부 펩타이드 잔기 중 −160°≤φ≤−50°, 100°≤ψ≤180°. N12 8/10, VidaL 12/14, 스크램블 7/10."],
        ["[확인] / [미확인] 표기", "이 패키지에서 직접 재계산·확인한 것 / 공개 자료 부재·비공개로 재계산하지 못한 것(195그룹·dN/dS·raw read 8건·SRA 상대 assembly·X 검색)."],
    ]
    st.append(make_table(gloss, [90, 413], font_size=6.5, leading=8.8))

    st.append(Spacer(1, 6))
    st.append(P(
        f"<b>문서 최종 업데이트: {UPDATE_TS}.</b> 본 보고서의 모든 수치는 2026-12-27(KST) 공개 데이터 응답과 AlphaFold Server 실측 4건(KARL-1 C-intein(130)+N12, seed 30601; +스크램블12, seed 30602; 융합 N12+C130 142 aa, seed 30603; VidaL C123+N16, seed 30604; 각 5모델=20모델)에 한정된다. "
        "습식 실험 검증 전 단계의 계산 프리프린트(로컬 패키지, 미투고 · DOI 미할당)이며, 모든 수치는 <code>scripts/01_analyze_af3_20models.py</code>·<code>scripts/phase1/analyze_survey.py</code>로 재계산 가능하다. "
        "AF3 Server 출력은 AlphaFold Server Output Terms of Use 적용을 받는다. 의료·임상 조언이 아니다.", "note"))

    return st


def main():
    story = build_story()
    doc = PaperDoc(OUT_PDF)
    doc.multiBuild(story)
    if os.path.exists(OUT_PDF):
        shutil.copyfile(OUT_PDF, PKG_PDF)
    try:
        import fitz
        d = fitz.open(OUT_PDF)
        n = d.page_count
        d.close()
    except Exception:
        n = -1
    print("built", OUT_PDF, os.path.getsize(OUT_PDF), "pages", n, "updated", UPDATE_TS)
    print("copied", PKG_PDF, os.path.getsize(PKG_PDF) if os.path.exists(PKG_PDF) else "-")


if __name__ == "__main__":
    main()
