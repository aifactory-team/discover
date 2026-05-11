#!/usr/bin/env python3
"""KIST PPTX 산출물의 DNA 준수 + outline 일치를 검증.

사용법:
    python qa_check.py \\
        --pptx _workspace/03_draft.pptx \\
        --dna _workspace/01_template_dna.json \\
        --outline _workspace/02_outline.json \\
        --report _workspace/04_qa_report.json
"""

import argparse
import json
import os
import sys

from pptx import Presentation
from pptx.util import Emu

TOLERANCE_IN = 0.15  # 좌표 허용 오차 (인치)


def emu_to_in(emu):
    if emu is None:
        return 0.0
    return float(emu) / 914400.0


def find_shape_near(slide, ref_pat, name_hint=None):
    """ref_pat의 좌표 근처에 있는 도형을 검색."""
    target_left = ref_pat['left_in']
    target_top = ref_pat['top_in']
    for shape in slide.shapes:
        try:
            l = emu_to_in(shape.left)
            t = emu_to_in(shape.top)
            if abs(l - target_left) <= TOLERANCE_IN and abs(t - target_top) <= TOLERANCE_IN:
                if name_hint is None or name_hint.lower() in (shape.name or '').lower():
                    return shape
        except Exception:
            continue
    return None


def has_picture(slide):
    for shape in slide.shapes:
        try:
            if shape.shape_type == 13:  # PICTURE
                return True
        except Exception:
            continue
    return False


def find_text(slide, target_text: str) -> bool:
    """슬라이드 어딘가에 target_text(또는 일부)가 있는지."""
    needle = (target_text or '').strip()
    if not needle:
        return True
    for shape in slide.shapes:
        try:
            if shape.has_text_frame:
                if needle in shape.text_frame.text:
                    return True
        except Exception:
            continue
    return False


def check_slide(slide, slide_spec, dna, is_first=False):
    issues = []
    cat = slide_spec.get('category', 'content-bullet')
    idx = slide_spec.get('index', 0)

    # 1. 제목 텍스트 존재
    if slide_spec.get('title') and cat != 'closing':
        if not find_text(slide, slide_spec['title']):
            issues.append({
                'type': 'missing_title',
                'description': f"제목 텍스트 '{slide_spec['title']}'를 슬라이드에서 찾을 수 없음",
                'fix_instruction': f"add_title_bar로 제목 추가"
            })

    # 2. KIST 로고 (1번 슬라이드 제외)
    if not is_first and cat != 'title':
        logo_pat = dna['patterns']['kist_logo']
        found_logo = has_picture(slide) or find_text(slide, 'KIST')
        if not found_logo:
            issues.append({
                'type': 'logo_missing',
                'description': "KIST 로고가 없음",
                'fix_instruction': f"DNA patterns.kist_logo 좌표에 로고 추가 ({logo_pat['left_in']}, {logo_pat['top_in']})"
            })

    # 3. 페이지 번호 (1번 슬라이드 제외)
    if not is_first and cat != 'title':
        if not find_text(slide, str(idx)):
            issues.append({
                'type': 'page_number_missing',
                'description': f"페이지 번호 {idx} 표시 없음",
                'fix_instruction': "add_page_number 호출"
            })

    # 4. bullet 콘텐츠 검증
    for bullet in slide_spec.get('bullets', [])[:3]:
        # bullet 텍스트가 길 경우 앞 일부만 확인
        snippet = bullet[:20]
        if snippet and not find_text(slide, snippet):
            issues.append({
                'type': 'missing_bullet',
                'description': f"bullet '{snippet}...' 누락",
                'fix_instruction': "outline의 bullet 항목을 본문에 추가"
            })
            break  # 한 슬라이드에 같은 종류 이슈는 1번만

    verdict = 'PASS' if not issues else 'FIX'
    return {
        'index': idx,
        'category': cat,
        'verdict': verdict,
        'issues': issues,
    }


def check(pptx_path, dna_json, outline_json):
    with open(dna_json, encoding='utf-8') as f:
        dna = json.load(f)
    with open(outline_json, encoding='utf-8') as f:
        outline = json.load(f)
    prs = Presentation(pptx_path)
    slide_specs = outline.get('slides', [])

    slide_results = []
    for i, slide in enumerate(prs.slides):
        spec = slide_specs[i] if i < len(slide_specs) else {'index': i + 1, 'category': 'unknown'}
        slide_results.append(check_slide(slide, spec, dna, is_first=(i == 0)))

    # 전체 슬라이드 수 비교
    global_issues = []
    if len(prs.slides) != len(slide_specs):
        global_issues.append({
            'type': 'slide_count_mismatch',
            'description': f"PPTX 슬라이드 수({len(prs.slides)}) ≠ outline 슬라이드 수({len(slide_specs)})",
            'fix_instruction': "outline에 맞춰 슬라이드 추가/제거"
        })

    n_pass = sum(1 for s in slide_results if s['verdict'] == 'PASS')
    n_fix = sum(1 for s in slide_results if s['verdict'] == 'FIX')
    overall = 'PASS' if (n_fix == 0 and not global_issues) else 'FIX'

    return {
        'overall': overall,
        'summary': f"전체 {len(slide_results)}장 중 PASS={n_pass}, FIX={n_fix}",
        'slides': slide_results,
        'global_issues': global_issues,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--pptx', required=True)
    p.add_argument('--dna', required=True)
    p.add_argument('--outline', required=True)
    p.add_argument('--report', required=True)
    args = p.parse_args()

    report = check(args.pptx, args.dna, args.outline)
    os.makedirs(os.path.dirname(os.path.abspath(args.report)), exist_ok=True)
    with open(args.report, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    # 사람 친화 출력
    print(f"Overall: {report['overall']}")
    print(report['summary'])
    if report['global_issues']:
        print(f"Global issues: {len(report['global_issues'])}")
    sys.exit(0 if report['overall'] == 'PASS' else 1)


if __name__ == '__main__':
    main()
