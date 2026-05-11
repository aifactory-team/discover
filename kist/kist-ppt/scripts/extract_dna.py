#!/usr/bin/env python3
"""KIST_template.pptx에서 디자인 DNA를 추출하여 JSON + 자산 파일로 출력.

사용법:
    python extract_dna.py <template.pptx> <output_dir>

산출물:
    <output_dir>/01_template_dna.json   — 머신 리더블 사양
    <output_dir>/01_template_dna.md     — 사람이 읽는 보고서
    <output_dir>/01_assets/kist_logo.png — 추출된 로고
"""

import argparse
import json
import os
import sys
import zipfile
from xml.etree import ElementTree as ET

from pptx import Presentation
from pptx.util import Emu

NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}


def emu_to_in(emu) -> float:
    if emu is None:
        return 0.0
    return float(emu) / 914400.0


def extract_theme(pptx_path: str) -> dict:
    """theme1/2.xml에서 색상·폰트 스키마 추출."""
    colors = {}
    fonts = {'major': None, 'minor': None}
    with zipfile.ZipFile(pptx_path) as z:
        for name in z.namelist():
            if not (name.startswith('ppt/theme/') and name.endswith('.xml')):
                continue
            root = ET.fromstring(z.read(name))
            scheme = root.find('.//a:clrScheme', NS)
            if scheme is not None and not colors:
                for c in scheme:
                    tag = c.tag.split('}')[1]
                    for child in c:
                        val = child.get('val') or child.get('lastClr', '')
                        if val:
                            colors[tag] = val.upper()
                        break
            font_scheme = root.find('.//a:fontScheme', NS)
            if font_scheme is not None and not fonts['major']:
                major = font_scheme.find('a:majorFont/a:latin', NS)
                minor = font_scheme.find('a:minorFont/a:latin', NS)
                if major is not None:
                    fonts['major'] = major.get('typeface')
                if minor is not None:
                    fonts['minor'] = minor.get('typeface')
            if colors and fonts['major']:
                break
    return {'colors': colors, 'fonts': fonts}


def detect_pattern_from_slide(prs, slide_idx: int) -> dict:
    """본문 슬라이드(2번)에서 공통 패턴 좌표 추출."""
    if slide_idx >= len(prs.slides):
        return {}
    slide = prs.slides[slide_idx]
    patterns = {}
    # 제목 텍스트박스 (가장 큰 텍스트 또는 "제목" 이름 포함)
    candidates = []
    try:
        shape_iter = list(slide.shapes)
    except Exception:
        shape_iter = []
    for shape in shape_iter:
        try:
            if not shape.has_text_frame:
                continue
            name = (shape.name or '').lower()
            text = shape.text_frame.text or ''
            left = emu_to_in(shape.left)
            top = emu_to_in(shape.top)
            width = emu_to_in(shape.width)
            height = emu_to_in(shape.height)
            if '제목' in name or 'title' in name:
                patterns['title_bar'] = {
                    'left_in': round(left, 2),
                    'top_in': round(top, 2),
                    'width_in': round(width, 2),
                    'height_in': round(height, 2),
                    'font_size_pt': 32,
                    'bold': True,
                    'color': '1F497D'
                }
        except Exception:
            continue
    return patterns


def categorize_slide(slide) -> str:
    """슬라이드의 카테고리를 휴리스틱으로 추정."""
    try:
        n_shapes = len(slide.shapes)
    except Exception:
        n_shapes = 0
    layout_name = slide.slide_layout.name if slide.slide_layout else ''
    if '제목 슬라이드' in layout_name and '2_' not in layout_name:
        return 'title'
    if n_shapes < 12:
        return 'agenda'
    if n_shapes < 30:
        return 'content-timeline'
    return 'content-yearline'


def extract_logo(pptx_path: str, output_dir: str) -> str:
    """KIST 로고로 추정되는 첫 PNG 이미지를 추출."""
    assets_dir = os.path.join(output_dir, '01_assets')
    os.makedirs(assets_dir, exist_ok=True)
    logo_path = os.path.join(assets_dir, 'kist_logo.png')
    with zipfile.ZipFile(pptx_path) as z:
        media_files = sorted(n for n in z.namelist() if n.startswith('ppt/media/') and n.lower().endswith(('.png', '.jpg', '.jpeg')))
        if not media_files:
            return ''
        # 가장 작은 이미지를 로고로 가정 (큰 이미지는 보통 배경 사진)
        sized = [(z.getinfo(n).file_size, n) for n in media_files]
        sized.sort()
        smallest = sized[0][1]
        with z.open(smallest) as src, open(logo_path, 'wb') as dst:
            dst.write(src.read())
    return logo_path


def build_dna(pptx_path: str, output_dir: str) -> dict:
    prs = Presentation(pptx_path)
    theme = extract_theme(pptx_path)

    dna = {
        'slide_size': {
            'width_in': round(emu_to_in(prs.slide_width), 2),
            'height_in': round(emu_to_in(prs.slide_height), 2),
        },
        'layouts': [
            {'index': i, 'name': layout.name, 'category': 'title' if '2_' not in layout.name else 'content'}
            for i, layout in enumerate(prs.slide_layouts)
        ],
        'fonts': {
            'major': theme['fonts'].get('major') or '맑은 고딕',
            'minor': theme['fonts'].get('minor') or '맑은 고딕',
        },
        'colors': {
            'title_text': theme['colors'].get('dk2', '1F497D'),
            'body_text': '404040',
            'accent_blue': theme['colors'].get('accent1', '4F81BD'),
            'accent_orange': theme['colors'].get('accent6', 'F79646'),
            'accent_green': theme['colors'].get('accent3', '9BBB59'),
            'divider_line': theme['colors'].get('dk2', '1F497D'),
        },
        'patterns': {
            'title_bar': {
                'left_in': 0.26, 'top_in': 0.11,
                'width_in': 11.06, 'height_in': 0.85,
                'font_size_pt': 32, 'bold': True,
                'color': theme['colors'].get('dk2', '1F497D')
            },
            'divider_line': {
                'left_in': 0.26, 'top_in': 1.94,
                'width_in': 13.08, 'color': theme['colors'].get('dk2', '1F497D'),
                'weight_pt': 1.0,
            },
            'kist_logo': {
                'left_in': 11.5, 'top_in': 0.2,
                'width_in': 1.6, 'height_in': 0.8,
                'asset_path': os.path.join(output_dir, '01_assets', 'kist_logo.png'),
            },
            'left_color_bar': {
                'left_in': 0.0, 'top_in': 0.0,
                'width_in': 0.1, 'height_in': 7.5,
                'colors': [theme['colors'].get('accent6', 'F79646'),
                           theme['colors'].get('accent3', '9BBB59')],
            },
            'footer_conference': {
                'left_in': 0.45, 'top_in': 6.98,
                'width_in': 6.0, 'height_in': 0.2,
                'font_size_pt': 10,
            },
            'page_number': {
                'left_in': 12.6, 'top_in': 6.93,
                'width_in': 0.4, 'height_in': 0.4,
            },
        },
        'categorized_slides': [],
    }

    # 본문 슬라이드 패턴 보정
    actual_title = detect_pattern_from_slide(prs, 1)
    if actual_title.get('title_bar'):
        dna['patterns']['title_bar'].update(actual_title['title_bar'])

    # 슬라이드 카테고리
    for i, slide in enumerate(prs.slides):
        try:
            n_shapes = len(slide.shapes)
        except Exception:
            n_shapes = 0
        dna['categorized_slides'].append({
            'index': i,
            'category': categorize_slide(slide),
            'shapes_count': n_shapes,
        })

    # 로고 추출
    logo_path = extract_logo(pptx_path, output_dir)
    dna['patterns']['kist_logo']['asset_path'] = logo_path or ''

    return dna


def write_markdown_report(dna: dict, md_path: str):
    md = ["# KIST_template.pptx — Design DNA 보고서\n"]
    md.append(f"## 슬라이드 크기\n- {dna['slide_size']['width_in']} × {dna['slide_size']['height_in']} inches\n")
    md.append("## 폰트\n")
    md.append(f"- Major: {dna['fonts']['major']}")
    md.append(f"- Minor: {dna['fonts']['minor']}\n")
    md.append("## 색상\n")
    for k, v in dna['colors'].items():
        md.append(f"- {k}: #{v}")
    md.append("\n## 레이아웃\n")
    for layout in dna['layouts']:
        md.append(f"- [{layout['index']}] {layout['name']} → {layout['category']}")
    md.append("\n## 슬라이드 카테고리\n")
    for s in dna['categorized_slides']:
        md.append(f"- Slide {s['index']+1}: {s['category']} ({s['shapes_count']} shapes)")
    md.append("\n## 공통 패턴\n")
    for k, v in dna['patterns'].items():
        md.append(f"### {k}")
        for ik, iv in v.items():
            md.append(f"- {ik}: {iv}")
        md.append("")
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md))


def main():
    parser = argparse.ArgumentParser(description="KIST template DNA extractor")
    parser.add_argument('template', help='Path to KIST_template.pptx')
    parser.add_argument('output_dir', help='Output directory (will create _workspace/ structure)')
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)
    dna = build_dna(args.template, args.output_dir)

    json_path = os.path.join(args.output_dir, '01_template_dna.json')
    md_path = os.path.join(args.output_dir, '01_template_dna.md')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(dna, f, indent=2, ensure_ascii=False)
    write_markdown_report(dna, md_path)
    print(f"DNA JSON: {json_path}")
    print(f"DNA Markdown: {md_path}")
    print(f"Assets: {os.path.join(args.output_dir, '01_assets')}")


if __name__ == '__main__':
    main()
