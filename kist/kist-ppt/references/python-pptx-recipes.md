# python-pptx 코드 레시피 — KIST 슬라이드 합성 (v2 Modern)

builder가 KIST 슬라이드를 합성할 때 사용하는 검증된 코드 패턴 모음. 모든 좌표는 inches, 색상은 hex 6자리. 디자인 토큰은 `COLORS` dict, 폰트는 항상 `set_font()` 헬퍼를 통해 적용.

## 목차

- [디자인 토큰](#디자인-토큰)
- [핵심 헬퍼](#핵심-헬퍼)
- [슬라이드 통째 복제](#슬라이드-통째-복제)
- [모던 카드 스타일](#모던-카드-스타일)
- [Shape Zone 분류](#shape-zone-분류)
- [텍스트 치환](#텍스트-치환)
- [카테고리별 합성 레시피](#카테고리별-합성-레시피)
- [archive Cleanup](#archive-cleanup)

---

## 디자인 토큰

```python
KOREAN_FONT = '맑은 고딕'

COLORS = {
    'primary':       '1F497D',
    'primary_light': '4F81BD',
    'text_strong':   '111827',
    'text_body':     '374151',
    'text_muted':    '6B7280',
    'text_subtle':   '9CA3AF',
    'border_light':  'E5E7EB',
    'bg_subtle':     'F9FAFB',
    'white':         'FFFFFF',
}
```

---

## 핵심 헬퍼

### set_font — 폰트 강제 통일 (latin + ea + cs)

```python
from pptx.oxml.ns import qn
from lxml import etree

def set_font(run, name='맑은 고딕', size_pt=14, bold=False, color_hex='374151'):
    """latin/eastAsia/cs 세 attribute 모두에 같은 폰트를 강제하여
    영문이 Cambria/Times로 fallback되는 사고 방지."""
    fname = name
    run.font.name = fname
    rPr = run._r.find(qn('a:rPr'))
    if rPr is None:
        rPr = etree.SubElement(run._r, qn('a:rPr'))
        run._r.insert(0, rPr)
    for tag in ('a:latin', 'a:ea', 'a:cs'):
        existing = rPr.find(qn(tag))
        if existing is not None:
            existing.set('typeface', fname)
        else:
            el = etree.SubElement(rPr, qn(tag))
            el.set('typeface', fname)
    run.font.size = Pt(size_pt)
    if bold is not None:
        run.font.bold = bold
    run.font.color.rgb = rgb(color_hex)
```

### setup_text_frame — 안전한 텍스트프레임 설정

```python
from pptx.enum.text import MSO_ANCHOR

def setup_text_frame(tf, vcenter=False, padding=0.2):
    tf.word_wrap = True
    tf.margin_left = in_(padding)
    tf.margin_right = in_(padding)
    tf.margin_top = in_(padding)
    tf.margin_bottom = in_(padding)
    if vcenter:
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
```

### add_soft_shadow — 카드용 부드러운 그림자

```python
def add_soft_shadow(shape):
    spPr = shape._element.find(qn('p:spPr'))
    if spPr is None:
        return
    existing = spPr.find(qn('a:effectLst'))
    if existing is not None:
        spPr.remove(existing)
    effect_xml = (
        '<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        '<a:outerShdw blurRad="63500" dist="25400" dir="5400000" algn="t" rotWithShape="0">'
        '<a:srgbClr val="000000"><a:alpha val="12000"/></a:srgbClr>'
        '</a:outerShdw>'
        '</a:effectLst>'
    )
    spPr.append(etree.fromstring(effect_xml))
```

---

## 슬라이드 통째 복제

```python
from copy import deepcopy

def clone_slide(prs, source_idx):
    """prs.slides[source_idx]를 통째로 복제하여 마지막에 추가.
    XML deepcopy + rels rId 재매핑으로 이미지·로고·그룹·차트가 모두 보존된다.
    """
    src = prs.slides[source_idx]
    new_slide = prs.slides.add_slide(src.slide_layout)
    
    # add_slide가 자동 생성한 placeholder 제거
    for shape in list(new_slide.shapes):
        sp = shape._element
        sp.getparent().remove(sp)
    
    # slideLayout/notesSlide는 add_slide가 처리하거나 슬라이드별 독립이어야 하므로 스킵
    SKIP_RELTYPES = {
        'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout',
        'http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide',
    }
    
    # rels rId 매핑
    rid_map = {}
    for rId, rel in src.part.rels.items():
        if rel.reltype in SKIP_RELTYPES:
            continue
        try:
            if rel.is_external:
                new_rid = new_slide.part.relate_to(rel.target_ref, rel.reltype, is_external=True)
            else:
                new_rid = new_slide.part.relate_to(rel.target_part, rel.reltype)
            rid_map[rId] = new_rid
        except Exception:
            continue
    
    # shape XML 복사 + 모든 r:* attribute의 rId 갱신
    rid_attrs = [qn('r:embed'), qn('r:link'), qn('r:id')]
    for shape in src.shapes:
        new_el = deepcopy(shape._element)
        for el in new_el.iter():
            for attr in rid_attrs:
                if attr in el.attrib:
                    old = el.attrib[attr]
                    if old in rid_map:
                        el.attrib[attr] = rid_map[old]
        new_slide.shapes._spTree.append(new_el)
    
    return new_slide
```

---

## 모던 카드 스타일

```python
from pptx.enum.shapes import MSO_SHAPE

def style_modern_card(box, fill=None, border=None, border_width=0.5, shadow=True, corner_adj=0.12):
    """카드를 모던 스타일로 변환 (흰 fill + 옅은 외곽선 + 그림자 + 둥근 모서리)."""
    fill = fill or COLORS['white']
    border = border or COLORS['border_light']
    box.fill.solid()
    box.fill.fore_color.rgb = rgb(fill)
    box.line.color.rgb = rgb(border)
    box.line.width = Pt(border_width)
    try:
        if box.adjustments:
            box.adjustments[0] = corner_adj
    except Exception:
        pass
    if shadow:
        add_soft_shadow(box)
```

---

## Shape Zone 분류

```python
from pptx.enum.shapes import MSO_SHAPE_TYPE

def classify_zone(shape, slide_w=13.33, slide_h=7.5):
    """shape가 chrome(보존) / body(클리어 가능) / title 등 어디 영역인지 판별."""
    try:
        l = emu_to_in(shape.left)
        t = emu_to_in(shape.top)
        w = emu_to_in(shape.width)
        h = emu_to_in(shape.height)
    except Exception:
        return 'unknown'
    name = (shape.name or '').lower()
    stype = shape.shape_type
    text = shape.text_frame.text.strip() if shape.has_text_frame else ''
    
    if stype == MSO_SHAPE_TYPE.PLACEHOLDER and ('슬라이드' in name or 'slide' in name.lower()):
        return 'page_num'
    if l < 0.5 and w < 0.6 and h > 1.5:
        return 'color_bar'
    if l < 2.0 and t < 0.7 and h < 0.3 and stype == MSO_SHAPE_TYPE.LINE:
        return 'top_mark'
    if l > 9.5 and t < 1.5 and w < 4.0:
        return 'logo'
    if stype == MSO_SHAPE_TYPE.LINE and h < 0.3 and w > 10:
        return 'divider'
    if t > slide_h - 1.2 and l < slide_w - 2.5 and shape.has_text_frame:
        return 'footer'
    if t > slide_h - 1.2 and l > slide_w - 2.5:
        return 'page_num'
    if '제목' in name or 'title' in name:
        return 'title'
    if t < 1.5 and l < 2.0 and w > 5.0 and shape.has_text_frame and len(text) > 0:
        return 'title'
    if l < 1.5 and t < 1.6 and shape.has_text_frame and 0 < len(text) <= 6:
        return 'side_label'
    return 'body'


def remove_zones(slide, zones_to_remove):
    to_remove = [s for s in slide.shapes if classify_zone(s) in zones_to_remove]
    for shape in to_remove:
        sp = shape._element
        sp.getparent().remove(sp)
```

---

## 텍스트 치환

```python
def replace_shape_text(shape, new_text, font_size=None, bold=None, color_hex=None):
    """shape의 텍스트를 단일 텍스트로 교체. 폰트는 항상 맑은 고딕 강제."""
    if not shape.has_text_frame:
        return
    tf = shape.text_frame
    # 기존 size/bold/color 보존
    saved_size = saved_bold = saved_color = None
    if tf.paragraphs and tf.paragraphs[0].runs:
        first_run = tf.paragraphs[0].runs[0]
        saved_size = first_run.font.size
        saved_bold = first_run.font.bold
        try:
            if first_run.font.color and first_run.font.color.type:
                saved_color = first_run.font.color.rgb
        except Exception:
            pass
    # 모든 단락 비우기 후 첫 단락에 새 텍스트
    for p in tf.paragraphs:
        for r in p.runs:
            r.text = ''
    p = tf.paragraphs[0]
    r = p.runs[0] if p.runs else p.add_run()
    r.text = new_text
    # set_font로 폰트 강제 통일
    final_size = font_size if font_size else (saved_size.pt if saved_size else 14)
    final_bold = bold if bold is not None else (saved_bold if saved_bold is not None else False)
    final_color = color_hex or (
        '{:02X}{:02X}{:02X}'.format(*saved_color) if saved_color else COLORS['text_body']
    )
    set_font(r, size_pt=final_size, bold=final_bold, color_hex=final_color)
```

---

## 카테고리별 합성 레시피

### content-bullet (모던)

```python
def _add_bullet_body(slide, spec):
    body_tb = slide.shapes.add_textbox(in_(0.7), in_(2.3), in_(12.0), in_(4.5))
    setup_text_frame(body_tb.text_frame, padding=0.0)
    tf = body_tb.text_frame
    
    first = True
    if spec.get('headline'):
        p = tf.paragraphs[0]
        r = p.add_run()
        r.text = spec['headline']
        set_font(r, size_pt=22, bold=True, color_hex=COLORS['primary'])
        p.space_after = Pt(22)
        p.line_spacing = 1.3
        first = False
    
    for bullet in spec.get('bullets', []):
        p = tf.add_paragraph() if not first else tf.paragraphs[0]
        first = False
        rm = p.add_run()
        rm.text = '■  '
        set_font(rm, size_pt=9, color_hex=COLORS['primary'])
        r = p.add_run()
        r.text = bullet
        set_font(r, size_pt=15, color_hex=COLORS['text_body'])
        p.space_after = Pt(10)
        p.line_spacing = 1.5
```

### content-card-grid (모던)

```python
def _add_card_grid_body(slide, spec):
    cards = spec.get('cards') or [{'headline': b, 'body': ''} for b in spec.get('bullets', [])]
    n = len(cards)
    if n == 0:
        return
    body_left, body_top, body_width = 0.7, 2.3, 12.0
    gap = 0.35
    card_w = (body_width - (n - 1) * gap) / n
    card_h = 4.3
    
    for i, card in enumerate(cards):
        left = body_left + i * (card_w + gap)
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                     in_(left), in_(body_top),
                                     in_(card_w), in_(card_h))
        style_modern_card(box, corner_adj=0.10)
        tf = box.text_frame
        setup_text_frame(tf, vcenter=True, padding=0.35)
        
        # 헤드라인
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = card.get('headline', '')
        set_font(r, size_pt=20, bold=True, color_hex=COLORS['primary'])
        p.line_spacing = 1.25
        p.space_after = Pt(14)
        
        # 본문 (개행 분리)
        for line in card.get('body', '').split('\n'):
            line = line.strip()
            if not line:
                continue
            p2 = tf.add_paragraph()
            p2.alignment = PP_ALIGN.CENTER
            r2 = p2.add_run()
            r2.text = line
            set_font(r2, size_pt=13.5, color_hex=COLORS['text_body'])
            p2.line_spacing = 1.5
            p2.space_after = Pt(2)
```

### content-section-divider (모던)

```python
def _add_section_body(slide, spec):
    roman_to_num = {'I':'01','II':'02','III':'03','IV':'04','V':'05'}
    section_label = roman_to_num.get(spec.get('section_number','I'), spec.get('section_number','I'))
    
    # 좌측 큰 두자리 숫자
    num_tb = slide.shapes.add_textbox(in_(1.0), in_(2.6), in_(3.2), in_(2.3))
    setup_text_frame(num_tb.text_frame, vcenter=True, padding=0.0)
    p = num_tb.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = section_label
    set_font(r, size_pt=130, bold=True, color_hex=COLORS['border_light'])
    
    # 가는 수직 디바이더
    sep = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, in_(4.3), in_(3.0), in_(0.04), in_(1.8))
    sep.fill.solid()
    sep.fill.fore_color.rgb = rgb(COLORS['primary'])
    sep.line.fill.background()
    
    # 우측 제목 (vertical center)
    title_tb = slide.shapes.add_textbox(in_(4.7), in_(3.0), in_(8.0), in_(1.8))
    setup_text_frame(title_tb.text_frame, vcenter=True, padding=0.0)
    p = title_tb.text_frame.paragraphs[0]
    r = p.add_run()
    r.text = spec.get('title', '')
    set_font(r, size_pt=36, bold=True, color_hex=COLORS['primary'])
```

### closing (모던)

```python
def _add_closing_body(slide, spec):
    # 헤드라인 + 연락처를 단일 textbox에 묶어 vertical center
    tb = slide.shapes.add_textbox(in_(1.5), in_(2.4), in_(10.3), in_(2.8))
    setup_text_frame(tb.text_frame, vcenter=True, padding=0.0)
    tf = tb.text_frame
    
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = spec.get('headline', '감사합니다.')
    set_font(r, size_pt=54, bold=True, color_hex=COLORS['primary'])
    p.space_after = Pt(36)
    p.line_spacing = 1.1
    
    if spec.get('contact'):
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        r2 = p2.add_run()
        r2.text = spec['contact']
        set_font(r2, size_pt=15, color_hex=COLORS['text_muted'])
        p2.line_spacing = 1.4
```

---

## archive Cleanup (PowerPoint 호환성)

```python
def cleanup_orphan_slides(pptx_path):
    """zip 레벨에서 orphan slide part + Content_Types Override 제거.
    PowerPoint "프레젠테이션 복구" 경고 방지.
    """
    import zipfile, shutil, os, re as _re
    from xml.etree import ElementTree as ET
    
    tmp = pptx_path + '.tmp'
    shutil.copy(pptx_path, tmp)
    NS_PKG = '{http://schemas.openxmlformats.org/package/2006/relationships}'
    SLIDE_TYPE = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide'
    NOTES_TYPE = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide'
    
    # 1) presentation.xml.rels에서 사용 슬라이드 식별
    with zipfile.ZipFile(tmp) as z:
        rels = z.read('ppt/_rels/presentation.xml.rels').decode('utf-8')
    used_slides = set(
        os.path.basename(r.get('Target', '')) 
        for r in ET.fromstring(rels).findall(f'{NS_PKG}Relationship')
        if r.get('Type') == SLIDE_TYPE
    )
    
    # 2) orphan slide의 notes 식별 + orphan paths 모음
    with zipfile.ZipFile(tmp) as z:
        used_notes = set()
        for sb in used_slides:
            try:
                cont = z.read(f'ppt/slides/_rels/{sb}.rels').decode('utf-8')
                for r in ET.fromstring(cont).findall(f'{NS_PKG}Relationship'):
                    if r.get('Type') == NOTES_TYPE:
                        used_notes.add(os.path.basename(r.get('Target', '')))
            except KeyError:
                pass
        all_names = z.namelist()
    
    orphan_paths = set()
    for name in all_names:
        if name.startswith('ppt/slides/slide') and name.endswith('.xml') and '_rels' not in name:
            if os.path.basename(name) not in used_slides:
                orphan_paths.add(name)
        # ... (slide rels, notesSlide도 동일 패턴)
    
    if not orphan_paths:
        os.remove(tmp)
        return
    
    # 3) 새 zip 생성 (orphan 제외, Content_Types regex로 정리)
    orphan_partnames = {'/' + p for p in orphan_paths}
    with zipfile.ZipFile(tmp) as src, zipfile.ZipFile(pptx_path, 'w', zipfile.ZIP_DEFLATED) as dst:
        for item in src.namelist():
            if item in orphan_paths:
                continue
            data = src.read(item)
            if item == '[Content_Types].xml':
                content = data.decode('utf-8')
                for partname in orphan_partnames:
                    pattern = _re.compile(r'<Override\s+[^>]*PartName="' + _re.escape(partname) + r'"[^>]*/>')
                    content = pattern.sub('', content)
                data = content.encode('utf-8')
            dst.writestr(item, data)
    os.remove(tmp)
```

> **중요**: ET.tostring()을 Content_Types.xml에 사용하면 namespace prefix가 `ns0:`로 강제 변환되어 PowerPoint/LibreOffice가 손상으로 인식한다. 반드시 regex 기반 line-level 제거 사용.

---

## 최종 빌드 호출

```python
CATEGORY_TO_SOURCE = {
    'title': 0,
    'agenda': 1,
    'content-timeline': 2,
    'content-yearline': 3,
    'content-section-divider': 1,
    'content-bullet': 1,
    'content-card-grid': 1,
    'content-comparison': 1,
    'content-image-text': 1,
    'closing': 1,
}

def build(template_path, dna_json, outline_json, output_path):
    with open(outline_json, encoding='utf-8') as f:
        outline = json.load(f)
    prs = Presentation(template_path)
    original_count = len(prs.slides)
    common_footer = outline.get('presentation', {}).get('event', '')
    
    for spec in outline.get('slides', []):
        cat = spec.get('category', 'content-bullet')
        if 'footer' not in spec:
            spec['footer'] = common_footer
        src_idx = CATEGORY_TO_SOURCE.get(cat, 1)
        new_slide = clone_slide(prs, src_idx)
        
        if cat == 'title':
            apply_title_slide(new_slide, spec)
        elif cat == 'agenda':
            apply_agenda_slide(new_slide, spec)
        elif cat in ('content-timeline', 'content-yearline'):
            apply_template_overlay(new_slide, spec)
        else:
            apply_content_with_chrome(new_slide, spec, cat)
        
        if spec.get('speaker_notes'):
            new_slide.notes_slide.notes_text_frame.text = spec['speaker_notes']
    
    # 원본 4장 삭제 (presentation level)
    delete_first_n_slides(prs, original_count)
    prs.save(output_path)
    
    # archive level cleanup (PowerPoint 호환성)
    cleanup_orphan_slides(output_path)
```
