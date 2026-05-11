#!/usr/bin/env python3
"""KIST PPT Builder v2 — 원본 슬라이드 통째 복제 + 텍스트 치환 방식.

핵심 원리:
1. KIST_template.pptx의 원본 4장을 그대로 보존(이미지·로고·컬러바·그룹 도형 포함)
2. outline의 각 슬라이드를 위해 원본에서 가장 적합한 슬라이드를 복제(clone_slide)
3. 복제본의 텍스트만 outline 콘텐츠로 치환, 본문 카테고리는 body 영역만 재구성
4. 빌드 끝에 원본 4장 삭제

사용법:
    python build_kist_pptx.py \\
        --template KIST_template.pptx \\
        --dna _workspace/01_template_dna.json \\
        --outline _workspace/02_outline.json \\
        --output _workspace/03_draft.pptx
"""

import argparse
import json
import os
from copy import deepcopy

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree


# ===== 모던 디자인 토큰 =====

KOREAN_FONT = '맑은 고딕'

COLORS = {
    'primary': '1F497D',       # KIST 다크 네이비 (제목·강조)
    'primary_light': '4F81BD', # 보조 블루
    'text_strong': '111827',   # 본문 강조 (거의 검정)
    'text_body': '374151',     # 본문 기본
    'text_muted': '6B7280',    # 보조 텍스트
    'text_subtle': '9CA3AF',   # 캡션
    'border_light': 'E5E7EB',  # 카드 외곽선
    'bg_subtle': 'F9FAFB',     # 옅은 회색 배경 (placeholder)
    'white': 'FFFFFF',
}


# ===== 기본 헬퍼 =====

def in_(v):
    return Inches(v)


def rgb(hexstr):
    h = (hexstr or '404040').lstrip('#')
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def set_font(run, name=None, size_pt=14, bold=False, color_hex='374151'):
    """기본 폰트 설정 (latin + eastAsia 동시 지정으로 한글·영문 모두 맑은 고딕)."""
    fname = name or KOREAN_FONT
    run.font.name = fname
    # latin + eastAsia + cs 모두 같은 폰트로 강제하여 영문/숫자/한글이 동일하게 렌더링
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


def add_soft_shadow(shape):
    """카드용 옅은 그림자 (modern card style)."""
    spPr = shape._element.find(qn('p:spPr'))
    if spPr is None:
        return
    # 기존 effectLst 제거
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


def style_modern_card(box, fill=None, border=None, border_width=0.5, shadow=True, corner_adj=0.12):
    """카드를 모던 스타일(흰 배경 + 옅은 외곽선 + 부드러운 그림자)로 변환."""
    fill = fill or COLORS['white']
    border = border or COLORS['border_light']
    box.fill.solid()
    box.fill.fore_color.rgb = rgb(fill)
    box.line.color.rgb = rgb(border)
    box.line.width = Pt(border_width)
    # corner radius 조정 — ROUNDED_RECTANGLE에 한해 적용
    try:
        if box.adjustments:
            box.adjustments[0] = corner_adj
    except Exception:
        pass
    if shadow:
        add_soft_shadow(box)


def setup_text_frame(tf, vcenter=False, padding=0.2):
    """텍스트프레임 공통 설정 (word_wrap + margin + auto-size 안전)."""
    tf.word_wrap = True
    tf.margin_left = in_(padding)
    tf.margin_right = in_(padding)
    tf.margin_top = in_(padding)
    tf.margin_bottom = in_(padding)
    if vcenter:
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE


def emu_to_in(emu):
    if emu is None:
        return 0.0
    return float(emu) / 914400.0


# ===== 슬라이드 통째 복제 =====

def clone_slide(prs, source_idx):
    """prs.slides[source_idx]를 통째로 복제하여 마지막에 추가.

    XML deepcopy + rels rId 재매핑으로 이미지·로고·그룹·차트가 모두 보존된다.
    """
    src = prs.slides[source_idx]
    new_slide = prs.slides.add_slide(src.slide_layout)

    # add_slide가 자동 생성한 placeholder 제거 (빈 캔버스로 시작)
    for shape in list(new_slide.shapes):
        sp = shape._element
        sp.getparent().remove(sp)

    # 원본 슬라이드 part의 rels(이미지/차트/링크 등)를 새 슬라이드 part로 복사하면서 rId 매핑 만들기
    # 단, slideLayout은 add_slide가 이미 생성했고, notesSlide는 슬라이드별로 독립이어야 함
    SKIP_RELTYPES = {
        'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout',
        'http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide',
    }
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

    # 모든 shape의 XML을 deepcopy하고, 안의 r:embed/r:link/r:id 참조를 새 rId로 갱신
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


def delete_first_n_slides(prs, n):
    """앞에서부터 n개 슬라이드를 sldIdLst에서 제거 (presentation 레벨).

    주의: python-pptx는 archive 레벨 part 삭제를 지원하지 않으므로,
    빌드 후 cleanup_orphan_slides()를 zip 레벨에서 호출해야 PowerPoint가
    파일을 손상으로 인식하지 않는다.
    """
    xml_slides = prs.slides._sldIdLst
    slides = list(xml_slides)
    for i in range(min(n, len(slides))):
        slide = slides[i]
        rId = slide.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
        try:
            prs.part.drop_rel(rId)
        except KeyError:
            pass
        xml_slides.remove(slide)


def cleanup_orphan_slides(pptx_path):
    """저장된 pptx에서 presentation.xml.rels가 참조하지 않는 slide*.xml,
    slide*.xml.rels, notesSlide*.xml 및 그 rels와 [Content_Types].xml의
    Override 항목을 모두 정리하여 PowerPoint 호환성을 보장한다.
    """
    import zipfile, shutil, os
    from xml.etree import ElementTree as ET

    tmp = pptx_path + '.tmp'
    shutil.copy(pptx_path, tmp)
    NS_PKG = '{http://schemas.openxmlformats.org/package/2006/relationships}'
    NS_CT = '{http://schemas.openxmlformats.org/package/2006/content-types}'
    SLIDE_TYPE = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide'
    NOTES_TYPE = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide'

    # 1) presentation.xml.rels에서 사용되는 slide 경로 모음
    with zipfile.ZipFile(tmp) as z:
        pres_rels = z.read('ppt/_rels/presentation.xml.rels').decode('utf-8')
    rels_root = ET.fromstring(pres_rels)
    used_slide_basenames = set()
    for rel in rels_root.findall(f'{NS_PKG}Relationship'):
        if rel.get('Type') == SLIDE_TYPE:
            used_slide_basenames.add(os.path.basename(rel.get('Target', '')))

    # 2) 사용되는 slide의 rels에서 notes slide 경로 모음
    used_notes_basenames = set()
    with zipfile.ZipFile(tmp) as z:
        for sb in used_slide_basenames:
            rels_name = f'ppt/slides/_rels/{sb}.rels'
            try:
                content = z.read(rels_name).decode('utf-8')
            except KeyError:
                continue
            root = ET.fromstring(content)
            for rel in root.findall(f'{NS_PKG}Relationship'):
                if rel.get('Type') == NOTES_TYPE:
                    used_notes_basenames.add(os.path.basename(rel.get('Target', '')))

    # 3) orphan으로 분류할 파일 경로 모음
    with zipfile.ZipFile(tmp) as z:
        all_names = z.namelist()

    orphan_paths = set()
    for name in all_names:
        # 사용되지 않는 slide*.xml
        if name.startswith('ppt/slides/slide') and name.endswith('.xml') and \
                '_rels' not in name and os.path.basename(name) not in used_slide_basenames:
            orphan_paths.add(name)
        # 그 슬라이드의 _rels
        if name.startswith('ppt/slides/_rels/slide') and name.endswith('.xml.rels'):
            basename = os.path.basename(name).replace('.rels', '')
            if basename not in used_slide_basenames:
                orphan_paths.add(name)
        # 사용되지 않는 notesSlide*.xml
        if name.startswith('ppt/notesSlides/notesSlide') and name.endswith('.xml') and \
                '_rels' not in name and os.path.basename(name) not in used_notes_basenames:
            orphan_paths.add(name)
        if name.startswith('ppt/notesSlides/_rels/notesSlide') and name.endswith('.xml.rels'):
            basename = os.path.basename(name).replace('.rels', '')
            if basename not in used_notes_basenames:
                orphan_paths.add(name)

    if not orphan_paths:
        os.remove(tmp)
        return

    # 4) 새 zip을 만들면서 orphan 제외 + Content_Types.xml의 Override 라인을 regex로 제거
    # ElementTree는 namespace prefix를 ns0/ns1로 강제 변환하므로 사용 금지.
    import re as _re
    orphan_partnames = {'/' + p for p in orphan_paths}
    with zipfile.ZipFile(tmp) as src, zipfile.ZipFile(pptx_path, 'w', zipfile.ZIP_DEFLATED) as dst:
        for item in src.namelist():
            if item in orphan_paths:
                continue
            data = src.read(item)
            if item == '[Content_Types].xml':
                content = data.decode('utf-8')
                for partname in orphan_partnames:
                    pattern = _re.compile(
                        r'<Override\s+[^>]*PartName="' + _re.escape(partname) + r'"[^>]*/>'
                    )
                    content = pattern.sub('', content)
                data = content.encode('utf-8')
            dst.writestr(item, data)
    os.remove(tmp)


# ===== Shape Zone 분류 (chrome vs body) =====

def classify_zone(shape, slide_w=13.33, slide_h=7.5):
    """shape가 chrome(보존)인지 body(콘텐츠)인지 분류."""
    try:
        l = emu_to_in(shape.left)
        t = emu_to_in(shape.top)
        w = emu_to_in(shape.width)
        h = emu_to_in(shape.height)
    except Exception:
        return 'unknown'

    name = (shape.name or '').lower()
    try:
        stype = shape.shape_type
    except Exception:
        stype = None
    text = ''
    try:
        if shape.has_text_frame:
            text = shape.text_frame.text.strip()
    except Exception:
        pass

    # 슬라이드 번호 placeholder
    if stype == MSO_SHAPE_TYPE.PLACEHOLDER and ('슬라이드' in name or 'slide' in name.lower()):
        return 'page_num'
    # 좌측 컬러바 (세로로 긴 좁은 도형)
    if l < 0.5 and w < 0.6 and h > 1.5:
        return 'color_bar'
    # 좌상단 짧은 가로 마커 (LINE/직선 connector)
    if l < 2.0 and t < 0.7 and h < 0.3 and stype == MSO_SHAPE_TYPE.LINE:
        return 'top_mark'
    # 우상단 KIST 로고 (그룹 또는 picture)
    if l > 9.5 and t < 1.5 and w < 4.0:
        return 'logo'
    # 헤더 디바이더 가로 라인 (전체 폭 가로선)
    if stype == MSO_SHAPE_TYPE.LINE and h < 0.3 and w > 10:
        return 'divider'
    # 푸터 영역 (학회/행사명 텍스트)
    if t > slide_h - 1.2 and l < slide_w - 2.5 and shape.has_text_frame:
        return 'footer'
    # 페이지 번호 텍스트박스
    if t > slide_h - 1.2 and l > slide_w - 2.5:
        return 'page_num'
    # 제목 텍스트박스 (이름 또는 좌측 상단 큰 영역)
    if '제목' in name or 'title' in name:
        return 'title'
    if t < 1.5 and l < 2.0 and w > 5.0 and shape.has_text_frame and len(text) > 0:
        return 'title'
    # 좌상단 큰 라벨 (예: "목 차" — 짧은 텍스트)
    if l < 1.5 and t < 1.6 and shape.has_text_frame and 0 < len(text) <= 6:
        return 'side_label'
    return 'body'


def remove_zones(slide, zones_to_remove):
    """주어진 zone에 해당하는 shape 제거."""
    to_remove = []
    for shape in slide.shapes:
        if classify_zone(shape) in zones_to_remove:
            to_remove.append(shape)
    for shape in to_remove:
        sp = shape._element
        sp.getparent().remove(sp)


def find_zone(slide, zone_name):
    for shape in slide.shapes:
        if classify_zone(shape) == zone_name:
            return shape
    return None


# ===== 텍스트 치환 헬퍼 =====

def replace_shape_text(shape, new_text, font_size=None, bold=None, color_hex=None):
    """shape의 텍스트를 단일 텍스트로 교체. 폰트는 항상 맑은 고딕(latin+ea+cs)으로 강제하여
    영문 Serif 깨짐을 방지한다. 색상/굵기는 기존 값을 보존하되 명시 인자가 우선.
    """
    if not shape.has_text_frame:
        return
    tf = shape.text_frame
    # 기존 첫 run의 size/bold/color 보존
    saved_size = None
    saved_bold = None
    saved_color = None
    if tf.paragraphs and tf.paragraphs[0].runs:
        first_run = tf.paragraphs[0].runs[0]
        saved_size = first_run.font.size
        saved_bold = first_run.font.bold
        try:
            if first_run.font.color and first_run.font.color.type:
                saved_color = first_run.font.color.rgb
        except Exception:
            pass

    # 모든 단락 비우기
    for p in tf.paragraphs:
        for r in p.runs:
            r.text = ''

    # 첫 단락에 새 텍스트
    p = tf.paragraphs[0]
    if p.runs:
        r = p.runs[0]
    else:
        r = p.add_run()
    r.text = new_text

    # 강제 한글 호환 폰트
    final_size = font_size if font_size else (saved_size.pt if saved_size else 14)
    final_bold = bold if bold is not None else (saved_bold if saved_bold is not None else False)
    if color_hex:
        final_color = color_hex
    elif saved_color:
        final_color = '{:02X}{:02X}{:02X}'.format(saved_color[0], saved_color[1], saved_color[2])
    else:
        final_color = COLORS['text_body']
    set_font(r, size_pt=final_size, bold=final_bold, color_hex=final_color)


def replace_multiline_shape(shape, lines, font_sizes=None):
    """shape의 텍스트를 여러 줄로 교체."""
    if not shape.has_text_frame:
        return
    tf = shape.text_frame
    # 폰트 보존
    saved_name = '맑은 고딕'
    if tf.paragraphs and tf.paragraphs[0].runs:
        saved_name = tf.paragraphs[0].runs[0].font.name or saved_name
    # 모든 단락 클리어
    for p in tf.paragraphs:
        for r in p.runs:
            r.text = ''
    # 새 줄 채우기
    for i, line in enumerate(lines):
        if i < len(tf.paragraphs):
            p = tf.paragraphs[i]
        else:
            p = tf.add_paragraph()
        if p.runs:
            r = p.runs[0]
        else:
            r = p.add_run()
        r.text = line
        r.font.name = saved_name
        if font_sizes and i < len(font_sizes):
            r.font.size = Pt(font_sizes[i])


# ===== 카테고리별 적용 =====

def apply_title_slide(slide, spec):
    """Slide 0 (title) 복제본에 title/subtitle 적용.

    원본 Slide 1 텍스트 구조:
    - TextBox 8 (4.59, 1.23): "OOOOO, OOOOOO" — 메인 발표 제목 영역
    - 그룹 10 (8.13, 6.57) 안의 TextBox: "한국과학기술연구원 원장" + "오상록"
      → 우하단 발표자 직책/이름
    """
    # 1) 메인 제목 박스 — OOOOO placeholder 또는 좌표 (4~5, 1~2) 기준
    main_replaced = False
    for shape in slide.shapes:
        if not shape.has_text_frame:
            continue
        text = shape.text_frame.text
        try:
            l = emu_to_in(shape.left); t = emu_to_in(shape.top)
        except Exception:
            l = t = 0
        is_main = ('OOOOO' in text) or (3.5 < l < 6.5 and 0.8 < t < 2.5 and 'TextBox' in (shape.name or ''))
        if is_main:
            lines = [spec.get('title', 'KIST Presentation')]
            if spec.get('subtitle'):
                lines.append(spec['subtitle'])
            replace_multiline_shape(shape, lines, font_sizes=[36, 20])
            # 사진 위 텍스트 → 흰색 강제 + 첫 줄 bold
            for i, p in enumerate(shape.text_frame.paragraphs):
                for r in p.runs:
                    if r.text:
                        r.font.color.rgb = rgb('FFFFFF')
                        r.font.name = '맑은 고딕'
                        if i == 0:
                            r.font.bold = True
            main_replaced = True
            break

    # 2) 우하단 발표자 직책/이름 그룹 — 두 줄짜리 TextBox 찾기
    if spec.get('speaker') or spec.get('subtitle'):
        affiliation_line = spec.get('affiliation') or ''
        speaker_line = spec.get('speaker') or ''
        for shape in slide.shapes:
            if shape.shape_type != MSO_SHAPE_TYPE.GROUP:
                continue
            try:
                gt = emu_to_in(shape.top)
            except Exception:
                gt = 0
            if gt < 5.5:  # 우하단 그룹만
                continue
            subs = []
            try:
                subs = list(shape.shapes)
            except Exception:
                pass
            text_subs = [s for s in subs if s.has_text_frame and s.text_frame.text.strip()]
            if len(text_subs) >= 2 and affiliation_line:
                replace_shape_text(text_subs[0], affiliation_line, color_hex='FFFFFF')
            if len(text_subs) >= 2 and speaker_line:
                replace_shape_text(text_subs[1], speaker_line, color_hex='FFFFFF')
            elif len(text_subs) == 1 and speaker_line:
                replace_shape_text(text_subs[0], speaker_line, color_hex='FFFFFF')
            break


def apply_agenda_slide(slide, spec):
    """Slide 1 (agenda) 복제본에 items 적용.

    원본 Slide 2의 그룹 1 (7.85, 2.67) 안에 항목 텍스트박스 3개:
    - TextBox 33: "과학기술 발전의 역사"
    - TextBox 37: "Agentic Science의 등장"
    - TextBox 41: "미국의 Genesis Mission과 우리의 전략"

    매칭 전략: 그룹 내부에서 텍스트 길이 5+ 인 텍스트박스를 top 좌표로 정렬.
    """
    items = spec.get('items', [])

    item_shapes = []
    for shape in slide.shapes:
        if shape.shape_type != MSO_SHAPE_TYPE.GROUP:
            continue
        try:
            subs = list(shape.shapes)
        except Exception:
            continue
        for sub in subs:
            if not sub.has_text_frame:
                continue
            text = sub.text_frame.text.strip()
            # Roman numeral 박스(직사각형)나 매우 짧은 라벨은 제외, 항목 텍스트만
            if len(text) < 5:
                continue
            try:
                t = emu_to_in(sub.top)
            except Exception:
                t = 0
            item_shapes.append((t, sub))

    item_shapes.sort()
    for i, (_, shape) in enumerate(item_shapes[:len(items)]):
        replace_shape_text(shape, items[i])

    # 푸터 치환
    footer = find_zone(slide, 'footer')
    if footer and spec.get('footer'):
        replace_shape_text(footer, spec['footer'])


def apply_template_overlay(slide, spec):
    """Slide 2/3 (content-timeline/yearline) 복제본 — 제목만 치환.

    템플릿의 복잡한 본문 그래픽은 그대로 보존 (사용자가 직접 편집).
    """
    title = find_zone(slide, 'title')
    if title and spec.get('title'):
        replace_shape_text(title, spec['title'])
    footer = find_zone(slide, 'footer')
    if footer and spec.get('footer'):
        replace_shape_text(footer, spec['footer'])


def apply_content_with_chrome(slide, spec, cat):
    """Slide 1 (또는 가용한 베이스) 복제본에서 본문만 클리어하고 카테고리별 콘텐츠 추가."""
    # 1. body / title / side_label 제거 (chrome 보존)
    remove_zones(slide, ['body', 'title', 'side_label'])

    # 2. 새 제목 추가 (closing은 별도 처리)
    if cat != 'closing' and spec.get('title'):
        tb = slide.shapes.add_textbox(in_(0.26), in_(0.11), in_(11.06), in_(0.85))
        p = tb.text_frame.paragraphs[0]
        r = p.add_run()
        r.text = spec['title']
        set_font(r, size_pt=32, bold=True, color_hex='1F497D')

    # 3. 카테고리별 본문
    if cat == 'content-section-divider':
        _add_section_body(slide, spec)
    elif cat == 'content-bullet':
        _add_bullet_body(slide, spec)
    elif cat == 'content-card-grid':
        _add_card_grid_body(slide, spec)
    elif cat == 'content-image-text':
        _add_image_text_body(slide, spec)
    elif cat == 'content-comparison':
        _add_card_grid_body(slide, spec)
    elif cat == 'closing':
        _add_closing_body(slide, spec)
    else:
        _add_bullet_body(slide, spec)  # 폴백

    # 4. 푸터 치환
    footer = find_zone(slide, 'footer')
    if footer and spec.get('footer'):
        replace_shape_text(footer, spec['footer'])


# ===== 본문 빌더 =====

def _add_section_body(slide, spec):
    """섹션 구분 슬라이드 — 모던 스타일.
    좌측 두자리 숫자(맑은 고딕, 옅은 회색) + 가는 수직 디바이더 + 우측 큰 제목.
    """
    # Roman → 두자리 숫자 (01, 02, ...) — Serif 'I' 회피
    section_input = spec.get('section_number', 'I')
    roman_to_num = {'I': '01', 'II': '02', 'III': '03', 'IV': '04', 'V': '05',
                    'VI': '06', 'VII': '07', 'VIII': '08', 'IX': '09', 'X': '10'}
    section_label = roman_to_num.get(section_input, section_input)

    # 큰 두자리 숫자 (좌측)
    num_tb = slide.shapes.add_textbox(in_(1.0), in_(2.6), in_(3.2), in_(2.3))
    setup_text_frame(num_tb.text_frame, vcenter=True, padding=0.0)
    p = num_tb.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = section_label
    set_font(r, size_pt=130, bold=True, color_hex=COLORS['border_light'])

    # 가는 수직 디바이더
    sep = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                 in_(4.3), in_(3.0), in_(0.04), in_(1.8))
    sep.fill.solid()
    sep.fill.fore_color.rgb = rgb(COLORS['primary'])
    sep.line.fill.background()

    # 섹션 제목 (우측, vertical center)
    title_tb = slide.shapes.add_textbox(in_(4.7), in_(3.0), in_(8.0), in_(1.8))
    setup_text_frame(title_tb.text_frame, vcenter=True, padding=0.0)
    p = title_tb.text_frame.paragraphs[0]
    r = p.add_run()
    r.text = spec.get('title', '')
    set_font(r, size_pt=36, bold=True, color_hex=COLORS['primary'])


def _add_bullet_body(slide, spec):
    """일반 본문 — 헤드라인 + 모던 정사각형 마커 bullet."""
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
        # 정사각형 마커
        rm = p.add_run()
        rm.text = '■  '
        set_font(rm, size_pt=9, color_hex=COLORS['primary'])
        # bullet 본문
        r = p.add_run()
        r.text = bullet
        set_font(r, size_pt=15, color_hex=COLORS['text_body'])
        p.space_after = Pt(10)
        p.line_spacing = 1.5


def _add_card_grid_body(slide, spec):
    """카드 격자 — 모던 흰 카드 + 옅은 외곽선 + 부드러운 그림자 + vertical center."""
    cards = spec.get('cards') or [
        {'headline': b, 'body': ''} for b in spec.get('bullets', [])
    ]
    n = len(cards)
    if n == 0:
        return

    body_left, body_top, body_width = 0.7, 2.3, 12.0
    gap = 0.35
    card_w = (body_width - (n - 1) * gap) / max(n, 1)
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

        # 본문 (개행 분리, 각 줄 별도 paragraph)
        body_text = card.get('body', '')
        if body_text:
            for line in body_text.split('\n'):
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


def _add_image_text_body(slide, spec):
    """좌측 이미지 + 우측 텍스트 — 모던 placeholder."""
    image_path = spec.get('image_path')
    img_left, img_top, img_w, img_h = 0.7, 2.3, 5.5, 4.4

    if image_path and os.path.exists(image_path):
        slide.shapes.add_picture(image_path, in_(img_left), in_(img_top),
                                 in_(img_w), in_(img_h))
    else:
        ph = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                    in_(img_left), in_(img_top),
                                    in_(img_w), in_(img_h))
        style_modern_card(ph, fill=COLORS['bg_subtle'],
                          border=COLORS['border_light'],
                          border_width=0.5, shadow=False, corner_adj=0.06)
        setup_text_frame(ph.text_frame, vcenter=True, padding=0.5)
        p = ph.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = spec.get('image_caption', '이미지')
        set_font(r, size_pt=14, color_hex=COLORS['text_subtle'])

    # 우측 텍스트
    text_tb = slide.shapes.add_textbox(in_(6.6), in_(2.3), in_(6.1), in_(4.4))
    setup_text_frame(text_tb.text_frame, padding=0.0)
    tf = text_tb.text_frame

    first = True
    if spec.get('headline'):
        p = tf.paragraphs[0]
        r = p.add_run()
        r.text = spec['headline']
        set_font(r, size_pt=20, bold=True, color_hex=COLORS['primary'])
        p.space_after = Pt(20)
        p.line_spacing = 1.3
        first = False

    for bullet in spec.get('bullets', []):
        p = tf.add_paragraph() if not first else tf.paragraphs[0]
        first = False
        rm = p.add_run()
        rm.text = '■  '
        set_font(rm, size_pt=8, color_hex=COLORS['primary'])
        r = p.add_run()
        r.text = bullet
        set_font(r, size_pt=14, color_hex=COLORS['text_body'])
        p.space_after = Pt(9)
        p.line_spacing = 1.5


def _add_closing_body(slide, spec):
    """마무리 슬라이드 — 화면 중앙에 헤드라인+연락처 vertical center."""
    tb = slide.shapes.add_textbox(in_(1.5), in_(2.4), in_(10.3), in_(2.8))
    setup_text_frame(tb.text_frame, vcenter=True, padding=0.0)
    tf = tb.text_frame

    # 헤드라인
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = spec.get('headline', '감사합니다.')
    set_font(r, size_pt=54, bold=True, color_hex=COLORS['primary'])
    p.space_after = Pt(36)
    p.line_spacing = 1.1

    # 연락처
    if spec.get('contact'):
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        r2 = p2.add_run()
        r2.text = spec['contact']
        set_font(r2, size_pt=15, color_hex=COLORS['text_muted'])
        p2.line_spacing = 1.4


# ===== 메인 빌드 =====

CATEGORY_TO_SOURCE = {
    'title': 0,
    'agenda': 1,
    'content-timeline': 2,
    'content-yearline': 3,
    'content-section-divider': 1,
    'content-bullet': 1,
    'content-card-grid': 1,
    'content-image-text': 1,
    'content-comparison': 1,
    'content-quote': 1,
    'content-stats': 1,
    'closing': 1,
}


def build(template_path, dna_json, outline_json, output_path, assets_dir=None, build_log_path=None):
    with open(outline_json, encoding='utf-8') as f:
        outline = json.load(f)

    prs = Presentation(template_path)
    original_count = len(prs.slides)

    common_footer = outline.get('presentation', {}).get('event', '')
    log_lines = ["# Build Log v2 (Clone-and-replace mode)\n"]
    log_lines.append(f"Template: {template_path}")
    log_lines.append(f"Original slides: {original_count}")
    log_lines.append("")

    for slide_spec in outline.get('slides', []):
        cat = slide_spec.get('category', 'content-bullet')
        if 'footer' not in slide_spec:
            slide_spec['footer'] = common_footer

        src_idx = CATEGORY_TO_SOURCE.get(cat, 1)
        if src_idx >= original_count:
            src_idx = min(1, original_count - 1)

        try:
            new_slide = clone_slide(prs, src_idx)

            if cat == 'title':
                apply_title_slide(new_slide, slide_spec)
            elif cat == 'agenda':
                apply_agenda_slide(new_slide, slide_spec)
            elif cat in ('content-timeline', 'content-yearline'):
                apply_template_overlay(new_slide, slide_spec)
            else:
                apply_content_with_chrome(new_slide, slide_spec, cat)

            if slide_spec.get('speaker_notes'):
                new_slide.notes_slide.notes_text_frame.text = slide_spec['speaker_notes']

            log_lines.append(f"- Slide {slide_spec.get('index')}: {cat} → cloned from src[{src_idx}]")
        except Exception as e:
            import traceback
            log_lines.append(f"- Slide {slide_spec.get('index')}: {cat} → FAILED: {e}")
            log_lines.append(f"  Traceback: {traceback.format_exc()[:500]}")

    # 원본 4장 삭제
    delete_first_n_slides(prs, original_count)
    log_lines.append(f"\nDeleted {original_count} original slides.")
    log_lines.append(f"Saved: {output_path} ({len(prs.slides)} slides)")

    prs.save(output_path)

    # archive 레벨 cleanup — PowerPoint 호환성 보장
    cleanup_orphan_slides(output_path)
    log_lines.append("Cleaned up orphan slide parts from archive.")

    if build_log_path:
        with open(build_log_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(log_lines))
    return output_path


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--template', required=True)
    p.add_argument('--dna', required=True)
    p.add_argument('--outline', required=True)
    p.add_argument('--output', required=True)
    p.add_argument('--assets', default=None)
    p.add_argument('--build-log', default=None)
    args = p.parse_args()
    out = build(args.template, args.dna, args.outline, args.output, args.assets, args.build_log)
    print(f"Built: {out}")


if __name__ == '__main__':
    main()
