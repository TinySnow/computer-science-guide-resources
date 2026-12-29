#!/usr/bin/env python3
"""Generate, validate and rasterize the Chapter 32 bus diagrams."""
from pathlib import Path
import subprocess

import generate_chapter32_svgs as gen
from build_chapter26_assets import audit_svg_text, render_svg_file, require

HERE = Path(__file__).resolve().parent
CONTENT = HERE.parents[2] / 'content' / '计算机组成原理' / 'chapter32'


def main():
    gen.main()
    validate, render = require('xmllint'), require('rsvg-convert')
    CONTENT.mkdir(parents=True, exist_ok=True)
    warnings = 0
    for name, _ in gen.TARGETS:
        svg = HERE / f'{name}.svg'
        subprocess.run([validate, '--noout', str(svg)], check=True)
        warnings += audit_svg_text(svg.read_text(encoding='utf-8'), name)
        render_svg_file(svg, CONTENT / f'{name}.png', render)
    if warnings:
        raise SystemExit(f'Layout warnings: {warnings}')


if __name__ == '__main__':
    main()
