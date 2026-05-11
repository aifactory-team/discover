#!/usr/bin/env python3
"""PPTX를 PDF로 변환하고 각 슬라이드를 JPG로 렌더링.

사용법:
    python render_thumbs.py <input.pptx> <output_dir> [--dpi 100]

요구사항:
    - libreoffice (soffice CLI)
    - poppler-utils (pdftoppm)

산출물:
    <output_dir>/slide-1.jpg, slide-2.jpg, ...
"""

import argparse
import os
import shutil
import subprocess
import sys


def check_tool(name):
    return shutil.which(name) is not None


def render(pptx_path: str, output_dir: str, dpi: int = 100) -> list:
    if not os.path.exists(pptx_path):
        raise FileNotFoundError(pptx_path)
    os.makedirs(output_dir, exist_ok=True)

    soffice = shutil.which('soffice') or shutil.which('libreoffice')
    pdftoppm = shutil.which('pdftoppm')
    if not soffice:
        print("WARNING: soffice/libreoffice not found. Skipping render.", file=sys.stderr)
        return []
    if not pdftoppm:
        print("WARNING: pdftoppm not found. Skipping render.", file=sys.stderr)
        return []

    # PDF 변환
    subprocess.run([soffice, '--headless', '--convert-to', 'pdf',
                    pptx_path, '--outdir', output_dir],
                   check=True, capture_output=True)
    base = os.path.splitext(os.path.basename(pptx_path))[0]
    pdf_path = os.path.join(output_dir, base + '.pdf')
    if not os.path.exists(pdf_path):
        raise RuntimeError(f"PDF not produced: {pdf_path}")

    # JPG 변환
    prefix = os.path.join(output_dir, 'slide')
    subprocess.run([pdftoppm, '-jpeg', '-r', str(dpi), pdf_path, prefix],
                   check=True, capture_output=True)

    return sorted([os.path.join(output_dir, f)
                   for f in os.listdir(output_dir)
                   if f.startswith('slide-') and f.endswith('.jpg')])


def main():
    p = argparse.ArgumentParser()
    p.add_argument('pptx')
    p.add_argument('output_dir')
    p.add_argument('--dpi', type=int, default=100)
    args = p.parse_args()
    images = render(args.pptx, args.output_dir, args.dpi)
    for img in images:
        print(img)


if __name__ == '__main__':
    main()
