"""
KIST 브랜드 룩 적용 — 간단한 KIST 소개 PPTX (5 slides, 16:9).

토큰 출처: ~/.claude/skills/kist-brand-guidelines/reference/tokens.css
디자인 원칙: sharp (border-radius:0), flat (no shadow 기본),
            primary = KIST red #E03710, signature gradient = #FF7E00 → #E03710,
            display = KIMM_Bold fallback (맑은 고딕), body = GmarketSans fallback (맑은 고딕).
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

# ───────────────────────── KIST tokens ─────────────────────────
RED         = RGBColor(0xE0, 0x37, 0x10)
RED_DARK    = RGBColor(0x98, 0x26, 0x0F)
ORANGE      = RGBColor(0xFF, 0x7E, 0x00)
UI_ACCENT   = RGBColor(0xD8, 0x47, 0x25)
UI_BLUE     = RGBColor(0x2A, 0x82, 0xD5)
INK         = RGBColor(0x00, 0x00, 0x00)
TEXT_GRAY   = RGBColor(0x55, 0x55, 0x55)
WARM_GRAY   = RGBColor(0x72, 0x70, 0x69)
SUB_GRAY    = RGBColor(0x88, 0x88, 0x88)
BORDER_SOFT = RGBColor(0xDD, 0xDD, 0xDD)
DIVIDER     = RGBColor(0xC8, 0xC8, 0xC8)
BG_SOFT     = RGBColor(0xF6, 0xF6, 0xF6)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
DARK_BG     = RGBColor(0x0D, 0x0D, 0x0D)
DARK_BG2    = RGBColor(0x1F, 0x0A, 0x05)

DISPLAY = "맑은 고딕"   # KIMM_Bold 폴백
BODY    = "맑은 고딕"   # GmarketSans 폴백

OUT = "sample-intro-deck.pptx"

# Logo PNG assets (§2 Key-Visual Rule — 모든 키비주얼에 반드시 삽입)
LOGO_LIGHT = "../assets/logos/logo_main.png"        # 219×52, red on white
LOGO_DARK  = "../assets/logos/logo_main_on.png"     # 219×52, red on dark plate
LOGO_BIG   = "../assets/logos/logo_white.png"       # 600×120, 고해상도

# ───────────────────────── helpers ─────────────────────────
def no_line(shape):
    shape.line.fill.background()

def solid(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color

def rect(slide, x, y, w, h, color, with_line=False, line_color=None, line_w=None):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    solid(s, color)
    if with_line and line_color is not None:
        s.line.color.rgb = line_color
        if line_w is not None:
            s.line.width = line_w
    else:
        no_line(s)
    # remove default shadow
    sppr = s._element.spPr
    for tag in ('a:effectLst',):
        for el in sppr.findall(qn(tag)):
            sppr.remove(el)
    eff = etree.SubElement(sppr, qn('a:effectLst'))
    return s

def gradient_bar(slide, x, y, w, h, ang=0):
    """오렌지 → 레드 시그니처 그라디언트 바"""
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    no_line(s)
    sppr = s._element.spPr
    for tag in ('a:solidFill', 'a:gradFill', 'a:noFill', 'a:blipFill', 'a:pattFill'):
        for el in sppr.findall(qn(tag)):
            sppr.remove(el)
    grad = etree.SubElement(sppr, qn('a:gradFill'))
    grad.set('flip', 'none'); grad.set('rotWithShape', '1')
    gs_lst = etree.SubElement(grad, qn('a:gsLst'))
    for pos, hex_v in [(0, 'FF7E00'), (100000, 'E03710')]:
        gs = etree.SubElement(gs_lst, qn('a:gs')); gs.set('pos', str(pos))
        clr = etree.SubElement(gs, qn('a:srgbClr')); clr.set('val', hex_v)
    lin = etree.SubElement(grad, qn('a:lin'))
    lin.set('ang', str(ang)); lin.set('scaled', '1')
    return s

def textbox(slide, x, y, w, h, runs, *, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    """
    runs: list of dicts: {text, size, bold, color, font, line_spacing}
    또는 list of lines, each line is list of run dicts.
    """
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Emu(0)
    tf.word_wrap = True
    tf.vertical_anchor = anchor

    # normalize: if first item is dict, single paragraph
    if runs and isinstance(runs[0], dict):
        paragraphs = [runs]
    else:
        paragraphs = runs

    for i, para_runs in enumerate(paragraphs):
        if i == 0:
            p = tf.paragraphs[0]
            # clear default run
            for r in list(p.runs):
                r._r.getparent().remove(r._r)
        else:
            p = tf.add_paragraph()
        p.alignment = align
        for rd in para_runs:
            run = p.add_run()
            run.text = rd.get("text", "")
            run.font.name = rd.get("font", BODY)
            run.font.size = Pt(rd.get("size", 18))
            run.font.bold = rd.get("bold", False)
            color = rd.get("color", INK)
            run.font.color.rgb = color
            if rd.get("letter_spacing"):
                # apply via XML spc attr (1/100 pt)
                rPr = run._r.get_or_add_rPr()
                rPr.set('spc', str(rd["letter_spacing"]))
    return tb

def line_segment(slide, x, y, w, h, color, weight=Pt(1)):
    """thin rectangle as line"""
    return rect(slide, x, y, w, h, color)

def add_logo(slide, path, x, y, w_in):
    """KIST 로고 PNG 삽입 (높이는 비율에 맞춰 자동) — §2 Key-Visual Rule"""
    return slide.shapes.add_picture(path, x, y, width=Inches(w_in))


# ───────────────────────── build deck ─────────────────────────
prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height

BLANK = prs.slide_layouts[6]


# ━━━━━━━━━━━━━━━━━━━━━━━ Slide 1: Cover ━━━━━━━━━━━━━━━━━━━━━━━
s1 = prs.slides.add_slide(BLANK)
# 다크 배경
rect(s1, 0, 0, SW, SH, DARK_BG)
# 우상단 광채 (orange tint 사각형으로 근사)
rect(s1, Inches(8), Inches(-0.5), Inches(6.5), Inches(4.5),
     RGBColor(0x2A, 0x0D, 0x05))
# 좌상단 시그니처 그라디언트 가는 띠 (상단 전체 가로)
gradient_bar(s1, 0, 0, SW, Inches(0.08))
# KIST 로고 — 다크 배경용 logo_main_on.png (§2 Key-Visual Rule)
add_logo(s1, LOGO_DARK, Inches(0.8), Inches(0.45), w_in=2.1)
# 로고 옆 한글 보조 텍스트
textbox(s1, Inches(3.05), Inches(0.78), Inches(4.0), Inches(0.4), [
    {"text": "한국과학기술연구원", "font": BODY, "size": 11, "color": RGBColor(0xCC, 0xCC, 0xCC), "letter_spacing": 200},
])
# eyebrow — 시그니처 그라디언트 사각형
gradient_bar(s1, Inches(0.8), Inches(2.7), Inches(2.3), Inches(0.36))
textbox(s1, Inches(0.85), Inches(2.71), Inches(2.2), Inches(0.34), [
    {"text": "INTRODUCTION TO KIST", "font": DISPLAY, "size": 11, "bold": True, "color": WHITE, "letter_spacing": 300},
], anchor=MSO_ANCHOR.MIDDLE)
# 메인 타이틀
textbox(s1, Inches(0.8), Inches(3.25), Inches(11), Inches(2.0), [
    [{"text": "도전과 혁신의 60년,", "font": DISPLAY, "size": 44, "bold": True, "color": WHITE}],
    [{"text": "대한민국 R&D의 출발점", "font": DISPLAY, "size": 44, "bold": True, "color": ORANGE}],
])
# 서브 타이틀
textbox(s1, Inches(0.8), Inches(5.3), Inches(11), Inches(0.6), [
    {"text": "한국과학기술연구원은 1966년 설립된 정부출연연구기관 제1호로,",
     "font": BODY, "size": 16, "color": RGBColor(0xE0, 0xE0, 0xE0)},
])
textbox(s1, Inches(0.8), Inches(5.65), Inches(11), Inches(0.6), [
    {"text": "기초·원천 기술부터 산업 응용까지 융합 R&D를 수행합니다.",
     "font": BODY, "size": 16, "color": RGBColor(0xE0, 0xE0, 0xE0)},
])
# 좌하단 그라디언트 두꺼운 띠 (강조)
gradient_bar(s1, 0, Inches(7.32), Inches(2.0), Inches(0.18))
# 우하단 슬라이드 번호 / 메타
textbox(s1, Inches(11.5), Inches(7.0), Inches(1.5), Inches(0.4), [
    {"text": "01 / 05", "font": DISPLAY, "size": 11, "color": RGBColor(0x88, 0x88, 0x88), "letter_spacing": 200},
], align=PP_ALIGN.RIGHT)


# ━━━━━━━━━━━━━━━━━━━━━━━ Slide 2: About ━━━━━━━━━━━━━━━━━━━━━━━
def page_header(slide, eyebrow, title):
    """공통 — 흰 배경 + 상단 가는 빨간 띠 + KIST 워드마크 좌상단 + 그라디언트 eyebrow + 큰 타이틀 + 밑줄"""
    rect(slide, 0, 0, SW, SH, WHITE)
    # 상단 가는 띠 (red)
    rect(slide, 0, 0, SW, Inches(0.08), RED)
    # 좌상단 KIST 로고 — 라이트 배경용 logo_main.png (§2 Key-Visual Rule)
    add_logo(slide, LOGO_LIGHT, Inches(0.6), Inches(0.32), w_in=1.45)
    # 로고 옆 한글 보조
    textbox(slide, Inches(2.18), Inches(0.55), Inches(3.5), Inches(0.4), [
        {"text": "한국과학기술연구원", "font": BODY, "size": 9, "color": WARM_GRAY, "letter_spacing": 200},
    ])
    # 우상단 슬라이드 라벨
    textbox(slide, Inches(10.5), Inches(0.42), Inches(2.4), Inches(0.4), [
        {"text": eyebrow, "font": DISPLAY, "size": 9, "bold": True, "color": SUB_GRAY, "letter_spacing": 300},
    ], align=PP_ALIGN.RIGHT)
    # 상단 디바이더
    rect(slide, Inches(0.6), Inches(1.05), Inches(12.13), Inches(0.012), DIVIDER)
    # 큰 타이틀
    textbox(slide, Inches(0.6), Inches(1.35), Inches(11), Inches(0.9), [
        {"text": title, "font": DISPLAY, "size": 30, "bold": True, "color": INK},
    ])
    # 타이틀 밑 그라디언트 56×4 띠
    gradient_bar(slide, Inches(0.6), Inches(2.05), Inches(0.7), Inches(0.05))

def page_footer(slide, n):
    """공통 — 하단 좌 카피라이트 + 우 슬라이드 번호"""
    rect(slide, Inches(0.6), Inches(6.95), Inches(12.13), Inches(0.01), DIVIDER)
    textbox(slide, Inches(0.6), Inches(7.05), Inches(8), Inches(0.4), [
        {"text": "KIST Look Reference · 본 자료는 kist-brand-guidelines 스킬의 데모입니다.",
         "font": BODY, "size": 9, "color": WARM_GRAY},
    ])
    textbox(slide, Inches(11.5), Inches(7.05), Inches(1.5), Inches(0.4), [
        {"text": f"{n:02d} / 05", "font": DISPLAY, "size": 10, "bold": True, "color": SUB_GRAY, "letter_spacing": 200},
    ], align=PP_ALIGN.RIGHT)

s2 = prs.slides.add_slide(BLANK)
page_header(s2, "ABOUT", "KIST는 어떤 기관입니까?")
# 왼쪽 큰 카피
textbox(s2, Inches(0.6), Inches(2.55), Inches(6.0), Inches(2.5), [
    [{"text": "대한민국", "font": DISPLAY, "size": 22, "bold": True, "color": INK}],
    [{"text": "정부출연연구기관 ", "font": DISPLAY, "size": 22, "bold": True, "color": INK},
     {"text": "1호", "font": DISPLAY, "size": 32, "bold": True, "color": RED}],
    [{"text": "1966년 설립, 60년의 R&D 헤리티지", "font": BODY, "size": 14, "color": TEXT_GRAY}],
])
# 왼쪽 본문
textbox(s2, Inches(0.6), Inches(4.7), Inches(6.0), Inches(2.0), [
    [{"text": "KIST(Korea Institute of Science and Technology)는",
      "font": BODY, "size": 13, "color": INK}],
    [{"text": "기초·원천 기술부터 산업 응용까지 폭넓은 분야에서",
      "font": BODY, "size": 13, "color": INK}],
    [{"text": "융합 R&D를 수행하는 대한민국 대표 종합 연구기관입니다.",
      "font": BODY, "size": 13, "color": INK}],
])

# 오른쪽 통계 카드 4개 (2x2 grid)
def stat_card(x, y, w, h, value, label, accent=RED):
    rect(s2, x, y, w, h, WHITE, with_line=True, line_color=BORDER_SOFT, line_w=Pt(0.75))
    # 좌측 색 바
    rect(s2, x, y, Emu(38100), h, accent)  # 4pt
    # value
    textbox(s2, x + Inches(0.35), y + Inches(0.3), w - Inches(0.5), Inches(0.7), [
        {"text": value, "font": DISPLAY, "size": 26, "bold": True, "color": accent},
    ])
    # label
    textbox(s2, x + Inches(0.35), y + Inches(1.05), w - Inches(0.5), Inches(0.5), [
        {"text": label, "font": BODY, "size": 11, "color": TEXT_GRAY},
    ])

cx = Inches(7.0); cw = Inches(2.85); ch = Inches(1.7); gap = Inches(0.15)
cy0 = Inches(2.55)
stat_card(cx,              cy0,           cw, ch, "1966",     "설립연도",          RED)
stat_card(cx + cw + gap,   cy0,           cw, ch, "60년+",   "R&D 헤리티지",      ORANGE)
stat_card(cx,              cy0 + ch + gap, cw, ch, "다분야",   "융합 R&D 영역",      UI_ACCENT)
stat_card(cx + cw + gap,   cy0 + ch + gap, cw, ch, "글로벌",   "국제 협력 네트워크", UI_BLUE)

# 인용 박스
textbox(s2, Inches(0.6), Inches(6.25), Inches(6.0), Inches(0.4), [
    [{"text": "“", "font": DISPLAY, "size": 22, "bold": True, "color": ORANGE},
     {"text": " World Class KIST — Return to You", "font": DISPLAY, "size": 12, "bold": True, "color": INK},
     {"text": " ”", "font": DISPLAY, "size": 22, "bold": True, "color": ORANGE}],
])
page_footer(s2, 2)


# ━━━━━━━━━━━━━━━━━━━━━━━ Slide 3: Vision & Mission ━━━━━━━━━━━━━━━━━━━━━━━
s3 = prs.slides.add_slide(BLANK)
page_header(s3, "VISION  &  MISSION", "우리가 만들고자 하는 미래")

def vm_card(x, y, w, h, eyebrow, title, body, accent=RED):
    rect(s3, x, y, w, h, WHITE, with_line=True, line_color=BORDER_SOFT, line_w=Pt(0.75))
    # 좌측 색 바
    rect(s3, x, y, Inches(0.06), h, accent)
    # eyebrow
    textbox(s3, x + Inches(0.55), y + Inches(0.35), w - Inches(0.8), Inches(0.35), [
        {"text": eyebrow, "font": DISPLAY, "size": 10, "bold": True, "color": accent, "letter_spacing": 400},
    ])
    # title
    textbox(s3, x + Inches(0.55), y + Inches(0.75), w - Inches(0.8), Inches(0.8), [
        {"text": title, "font": DISPLAY, "size": 22, "bold": True, "color": INK},
    ])
    # divider
    rect(s3, x + Inches(0.55), y + Inches(1.55), Inches(0.5), Inches(0.02), accent)
    # body
    textbox(s3, x + Inches(0.55), y + Inches(1.78), w - Inches(0.8), h - Inches(2.2),
            [[{"text": line, "font": BODY, "size": 13, "color": TEXT_GRAY}] for line in body])

cw = Inches(5.95); ch = Inches(4.0); gap = Inches(0.25)
cx0 = Inches(0.6); cy0 = Inches(2.55)
vm_card(cx0, cy0, cw, ch, "VISION",
        "세계가 신뢰하는\n선도형 연구기관",
        ["·  대한민국 과학기술 혁신의 중심",
         "·  국제 협력으로 확장되는 KIST 모델",
         "·  난제 해결을 위한 융합형 R&D",
         "·  미래세대를 위한 지속 가능한 기술"],
        accent=RED)
vm_card(cx0 + cw + gap, cy0, cw, ch, "MISSION",
        "도전적 R&D로\n국민과 미래에 기여",
        ["·  기초·원천 기술의 한계 돌파",
         "·  산업 난제와 사회 문제 해결",
         "·  인재 양성과 지식 확산",
         "·  공공 가치 창출과 국가 경쟁력 강화"],
        accent=ORANGE)
page_footer(s3, 3)


# ━━━━━━━━━━━━━━━━━━━━━━━ Slide 4: Research Areas ━━━━━━━━━━━━━━━━━━━━━━━
s4 = prs.slides.add_slide(BLANK)
page_header(s4, "RESEARCH  AREAS", "융합형 R&D 핵심 영역")

# 6개 영역을 3x2 그리드
def area_card(x, y, w, h, num, title, desc):
    rect(s4, x, y, w, h, WHITE, with_line=True, line_color=BORDER_SOFT, line_w=Pt(0.75))
    # number (KIMM display, 큰 빨강)
    textbox(s4, x + Inches(0.35), y + Inches(0.3), Inches(0.8), Inches(0.6), [
        {"text": num, "font": DISPLAY, "size": 22, "bold": True, "color": RED},
    ])
    # title divider
    rect(s4, x + Inches(0.35), y + Inches(0.95), Inches(0.4), Inches(0.02), UI_ACCENT)
    # title
    textbox(s4, x + Inches(0.35), y + Inches(1.15), w - Inches(0.5), Inches(0.5), [
        {"text": title, "font": DISPLAY, "size": 15, "bold": True, "color": INK},
    ])
    # desc
    textbox(s4, x + Inches(0.35), y + Inches(1.65), w - Inches(0.5), h - Inches(1.9), [
        {"text": desc, "font": BODY, "size": 11, "color": TEXT_GRAY},
    ])

cw = Inches(3.95); ch = Inches(2.2); gap = Inches(0.2)
cx0 = Inches(0.6); cy0 = Inches(2.55)
areas = [
    ("01", "차세대 반도체",      "양자·신소재 기반 차세대 반도체 소자·공정 연구"),
    ("02", "이차전지 · 에너지",  "고에너지밀도 전지·청정 에너지 변환 시스템"),
    ("03", "양자 · AI",          "양자정보 처리·AI 융합 컴퓨팅 플랫폼"),
    ("04", "바이오 · 뇌과학",     "단백질 구조·뇌-기계 인터페이스·신약 후보 발굴"),
    ("05", "로봇 · 자율시스템",   "휴머노이드·재난로봇·자율 의사결정 알고리즘"),
    ("06", "기후 · 환경",         "수소·CO₂ 전환·도시 기후 회복력 기술"),
]
for i, (num, t, d) in enumerate(areas):
    col = i % 3
    row = i // 3
    x = cx0 + (cw + gap) * col
    y = cy0 + (ch + gap) * row
    area_card(x, y, cw, ch, num, t, d)
page_footer(s4, 4)


# ━━━━━━━━━━━━━━━━━━━━━━━ Slide 5: Closing ━━━━━━━━━━━━━━━━━━━━━━━
s5 = prs.slides.add_slide(BLANK)
rect(s5, 0, 0, SW, SH, DARK_BG)
# 우상단 광채
rect(s5, Inches(8), Inches(-0.5), Inches(6.5), Inches(4.5), RGBColor(0x2A, 0x0D, 0x05))
# 상단 가는 그라디언트 띠
gradient_bar(s5, 0, 0, SW, Inches(0.08))

# eyebrow
gradient_bar(s5, Inches(0.8), Inches(2.4), Inches(1.5), Inches(0.36))
textbox(s5, Inches(0.85), Inches(2.41), Inches(1.4), Inches(0.34), [
    {"text": "THANK YOU", "font": DISPLAY, "size": 11, "bold": True, "color": WHITE, "letter_spacing": 300},
], anchor=MSO_ANCHOR.MIDDLE)

# 큰 메시지
textbox(s5, Inches(0.8), Inches(3.0), Inches(11), Inches(2.0), [
    [{"text": "RE:TURN", "font": DISPLAY, "size": 56, "bold": True, "color": WHITE,  "letter_spacing": 100}],
    [{"text": "to YOU",   "font": DISPLAY, "size": 56, "bold": True, "color": ORANGE, "letter_spacing": 100}],
])
# 한국어 보조
textbox(s5, Inches(0.8), Inches(5.7), Inches(11), Inches(0.5), [
    {"text": "다시, 국민과 미래를 향해.",
     "font": BODY, "size": 17, "color": RGBColor(0xE0, 0xE0, 0xE0)},
])
# 컨택트 카드 (다크 위 흰 라인)
rect(s5, Inches(0.8), Inches(6.35), Inches(7.5), Inches(0.012), RGBColor(0x55, 0x55, 0x55))
textbox(s5, Inches(0.8), Inches(6.5), Inches(11), Inches(0.4), [
    [{"text": "kist.re.kr",                     "font": DISPLAY, "size": 13, "bold": True, "color": WHITE,    "letter_spacing": 200},
     {"text": "    ·    ",                     "font": BODY,    "size": 13,                "color": SUB_GRAY},
     {"text": "서울특별시 성북구 화랑로14길 5",   "font": BODY,    "size": 12,                "color": RGBColor(0xCC, 0xCC, 0xCC)},
     {"text": "    ·    ",                     "font": BODY,    "size": 13,                "color": SUB_GRAY},
     {"text": "02-958-5114",                   "font": BODY,    "size": 12,                "color": RGBColor(0xCC, 0xCC, 0xCC)}],
])

# 좌하단 두꺼운 그라디언트 띠
gradient_bar(s5, 0, Inches(7.32), Inches(2.0), Inches(0.18))
# 우하단 메타
textbox(s5, Inches(11.5), Inches(7.0), Inches(1.5), Inches(0.4), [
    {"text": "05 / 05", "font": DISPLAY, "size": 11, "color": RGBColor(0x88, 0x88, 0x88), "letter_spacing": 200},
], align=PP_ALIGN.RIGHT)
# 좌상단 KIST 로고 — 다크 배경용 (마무리 슬라이드 §2 Key-Visual Rule)
add_logo(s5, LOGO_DARK, Inches(0.8), Inches(0.45), w_in=1.7)
textbox(s5, Inches(2.7), Inches(0.75), Inches(4.0), Inches(0.4), [
    {"text": "한국과학기술연구원", "font": BODY, "size": 11, "color": RGBColor(0xCC, 0xCC, 0xCC), "letter_spacing": 200},
])


# ───────────────────────── save ─────────────────────────
prs.save(OUT)
print(f"WROTE {OUT}")
