#!/usr/bin/env python3
"""Generate the three SVG prototypes for Chapter 22 (accumulator)."""

from __future__ import annotations

from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent

NAVY = "#0B2855"
BLUE = "#1568E0"
BLUE_TEXT = "#155ECF"
BLUE_MID = "#5295DF"
BLUE_BORDER = "#6C9FE8"
BLUE_BG = "#EFF7FE"
BLUE_BG_SOFT = "#F5F8FE"
BLUE_DIV = "#C4D4E9"
MUTED = "#65748D"
GREEN = "#087F3F"
GREEN_BORDER = "#259A5E"
GREEN_BG = "#F0FAF3"
ORANGE = "#E46420"
ORANGE_BRIGHT = "#F85C0C"
ORANGE_TEXT = "#C84500"
ORANGE_BG = "#FEF7F0"
ORANGE_BG_DEEP = "#FEF2E5"
BG = "#FFFEFF"


def svg_open(title: str, desc: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1672" height="941" viewBox="0 0 1672 941" role="img" aria-labelledby="title desc">
  <title id="title">{escape(title)}</title>
  <desc id="desc">{escape(desc)}</desc>
  <defs>
    <style>
      .cn{{font-family:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif}}
      .mono{{font-family:"SFMono-Regular",Menlo,Consolas,monospace}}
      .navy{{fill:{NAVY}}}
      .muted{{fill:{MUTED}}}
    </style>
    <marker id="arrow-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.8" markerHeight="6.8" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{BLUE}"/>
    </marker>
    <marker id="arrow-orange" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.8" markerHeight="6.8" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{ORANGE}"/>
    </marker>
    <marker id="arrow-step" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="{BLUE_MID}"/>
    </marker>
  </defs>
  <rect width="1672" height="941" fill="{BG}"/>
'''


def header_block(title: str, subtitle: str) -> str:
    return (
        f'  <text x="54" y="74" class="cn navy" font-size="54" font-weight="750">{escape(title)}</text>\n'
        f'  <text x="54" y="122" class="cn navy" font-size="26" font-weight="400">{escape(subtitle)}</text>\n'
    )


def keypoint_bar(body: str) -> str:
    return f'''
  <!-- 底部关键点提示框：复刻冯·诺依曼体系结构基线 -->
  <rect x="48" y="812" width="1576" height="98" rx="16" fill="#FFFFFF" stroke="{BLUE_BORDER}" stroke-width="2" stroke-dasharray="10 8"/>
  <g transform="translate(80 826)" fill="none" stroke="{BLUE}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">
    <path d="M28 6C13 6 4 16 4 28C4 37 10 43 16 49C19 52 20 56 20 59H36C36 56 37 52 40 49C46 43 52 37 52 28C52 16 43 6 28 6Z" fill="#FFFFFF"/>
    <path d="M20 64H36M22 70H34M25 76H31"/>
    <path d="M22 46V33L28 39L34 33V46"/>
    <path d="M28 -3V-11M4 5L-2 -1M52 5L58 -1M-2 28H-11M58 28H67"/>
  </g>
  <line x1="168" y1="830" x2="168" y2="892" stroke="{BLUE_BORDER}" stroke-width="1.8"/>
  <text x="198" y="873" class="cn" font-size="25"><tspan fill="{BLUE}" font-weight="700">关键点：</tspan><tspan dx="12" fill="{NAVY}" font-weight="400">{escape(body)}</tspan></text>
'''


def icon_input(x: float, y: float) -> str:
    return f'''  <g transform="translate({x} {y})" fill="none" stroke="{NAVY}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">
    <rect x="-4" y="-24" width="28" height="48" rx="6" fill="#FFFFFF"/>
    <path d="M-28 -13H-9M-13 -18L-8 -13L-13 -8"/>
    <path d="M-28 0H-9M-13 -5L-8 0L-13 5"/>
    <path d="M-28 13H-9M-13 8L-8 13L-13 18"/>
  </g>'''


def icon_alu(x: float, y: float) -> str:
    return f'''  <g transform="translate({x} {y})" fill="none" stroke="{NAVY}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">
    <rect x="-25" y="-27" width="50" height="54" rx="9" fill="#FFFFFF"/>
    <path d="M-35 -11H-25M-35 11H-25M25 0H36"/>
    <path d="M-8 0H8M0 -8V8"/>
  </g>'''


def icon_reg(x: float, y: float) -> str:
    return f'''  <g transform="translate({x} {y})" fill="none" stroke="{NAVY}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">
    <rect x="-26" y="-23" width="52" height="46" rx="7" fill="#FFFFFF"/>
    <path d="M-12 -23V-32M12 -23V-32M-12 23V32M12 23V32"/>
    <path d="M-16 3H4M-10 -2L-5 3L-10 8"/>
    <path d="M7 23L16 23L11.5 15Z" fill="{NAVY}"/>
  </g>'''


# ---------------------------------------------------------------------------
# 图 1：累加器反馈回路结构图（静态 PNG）
# ---------------------------------------------------------------------------

def build_structure_svg() -> str:
    parts = [svg_open(
        "累加器：把算出的结果接回输入",
        "新加数送入 ALU 的 B 端，ALU 结果送入累加器入口 D，累加器保存的当前总和 Q 经反馈线送回 ALU 的 A 端；寄存器由时钟控制，只在边沿更新。",
    )]
    parts.append(header_block(
        "累加器：把算出的结果接回输入",
        "新加数接 B 端，寄存器把“到目前为止的和”送回 A 端——ALU 负责算，寄存器负责记。",
    ))

    # 轻量分区虚线：表达反馈回路范围
    parts.append(f'''
  <rect x="72" y="138" width="1396" height="464" rx="24" fill="none" stroke="{BLUE_DIV}" stroke-width="1.8" stroke-dasharray="10 8"/>
  <text x="102" y="174" class="cn" fill="{BLUE_MID}" font-size="20" font-weight="700">累加反馈回路</text>
''')

    # 时钟（顶部进入累加器，橙色控制线）
    parts.append(f'''
  <rect x="1185" y="152" width="160" height="46" rx="12" fill="{ORANGE_BG_DEEP}" stroke="{ORANGE}" stroke-width="2"/>
  <text x="1265" y="183" class="cn" fill="{ORANGE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">CLK 时钟</text>
  <path d="M1265 198V220" fill="none" stroke="{ORANGE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-orange)"/>
''')

    # 新加数输入卡
    parts.append(f'''
  <rect x="110" y="262" width="224" height="144" rx="18" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2.2"/>
  <text x="222" y="302" class="cn" fill="{BLUE_TEXT}" font-size="25" font-weight="700" text-anchor="middle">新加数</text>
  <text x="222" y="334" class="cn navy" font-size="20" text-anchor="middle">送往 B 端</text>
  <rect x="134" y="348" width="176" height="40" rx="10" fill="#FFFFFF" stroke="{BLUE_DIV}" stroke-width="1.4"/>
  <text x="222" y="376" class="cn navy" font-size="21" font-weight="700" text-anchor="middle">2、3、4 …</text>
''')

    # ALU 模块
    parts.append(f'''
  <rect x="540" y="226" width="270" height="220" rx="20" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2.4"/>
  <text x="675" y="282" class="mono navy" font-size="36" font-weight="750" text-anchor="middle">ALU</text>
  <text x="675" y="314" class="cn" fill="{ORANGE_TEXT}" font-size="20" text-anchor="middle">算术逻辑单元</text>
  <rect x="572" y="336" width="206" height="56" rx="12" fill="#FFFFFF" stroke="{ORANGE_BRIGHT}" stroke-width="1.6"/>
  <text x="675" y="374" class="mono navy" font-size="28" font-weight="700" text-anchor="middle">A + B</text>
  <text x="675" y="424" class="cn muted" font-size="18" text-anchor="middle">组合逻辑：只看当前输入</text>
''')

    # 累加器（寄存器）模块
    parts.append(f'''
  <rect x="1100" y="226" width="330" height="220" rx="20" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.4"/>
  <text x="1130" y="276" class="cn" fill="{GREEN}" font-size="30" font-weight="700">累加器</text>
  <rect x="1300" y="248" width="106" height="36" rx="10" fill="#FFFFFF" stroke="{GREEN_BORDER}" stroke-width="1.5"/>
  <text x="1353" y="273" class="cn" fill="{GREEN}" font-size="20" font-weight="700" text-anchor="middle">寄存器</text>
  <rect x="1132" y="300" width="266" height="74" rx="12" fill="#FFFFFF" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="1265" y="347" class="cn navy" font-size="26" font-weight="700" text-anchor="middle">Q = 目前总和</text>
  <text x="1265" y="412" class="cn" fill="{GREEN}" font-size="20" text-anchor="middle">平时保持，只在时钟边沿更新</text>
  <path d="M1254 226L1276 226L1265 242Z" fill="none" stroke="{ORANGE}" stroke-width="2" stroke-linejoin="round"/>
''')

    # 数据通路连线（统一主蓝）
    parts.append(f'''
  <!-- B 端输入 -->
  <path d="M338 334H534" fill="none" stroke="{BLUE}" stroke-width="3.2" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text x="436" y="320" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">新加数 B</text>

  <!-- ALU 结果送往累加器 D -->
  <path d="M814 300H1094" fill="none" stroke="{BLUE}" stroke-width="3.2" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text x="954" y="278" class="cn" fill="{BLUE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">ALU 结果（新总和）</text>
  <text x="1064" y="330" class="mono" fill="{BLUE_TEXT}" font-size="20" font-weight="700" text-anchor="end">D</text>

  <!-- 反馈回路：Q 送回 ALU 的 A 端 -->
  <path d="M1210 446V540Q1210 556 1194 556H641Q625 556 625 540V450" fill="none" stroke="{BLUE}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <rect x="775" y="534" width="280" height="44" rx="10" fill="#FFFFFF" stroke="{BLUE_DIV}" stroke-width="1.5"/>
  <text x="915" y="563" class="cn navy" font-size="20" font-weight="700" text-anchor="middle">当前总和送回 A 端</text>
  <text x="643" y="476" class="mono" fill="{BLUE_TEXT}" font-size="20" font-weight="700" text-anchor="start">A</text>
''')

    # 底部三张职责卡（图标左 + 竖分隔线 + 标题与说明右）
    cards = [
        (54, BLUE, BLUE_BG, BLUE_TEXT, "新加数（B 端）", "每一拍送来一个新加数", "依次送入 2、3、4", icon_input),
        (586, ORANGE, ORANGE_BG, ORANGE_TEXT, "ALU：只管计算", "把 A 端旧总和加上 B 端新加数", "输入相同，输出就相同", icon_alu),
        (1118, GREEN_BORDER, GREEN_BG, GREEN, "累加器：负责记住", "把 ALU 的结果存成当前总和", "结果只在边沿写入，不半路乱跑", icon_reg),
    ]
    for x, border, bg_fill, title_color, title, line1, line2, icon_fn in cards:
        parts.append(f'''
  <rect x="{x}" y="628" width="500" height="150" rx="18" fill="{bg_fill}" stroke="{border}" stroke-width="2"/>
  {icon_fn(x + 58, 703)}
  <line x1="{x + 112}" y1="656" x2="{x + 112}" y2="750" stroke="{border}" stroke-width="1.5" opacity="0.55"/>
  <text x="{x + 136}" y="674" class="cn" fill="{title_color}" font-size="26" font-weight="700">{escape(title)}</text>
  <text x="{x + 136}" y="714" class="cn navy" font-size="21">{escape(line1)}</text>
  <text x="{x + 136}" y="748" class="cn muted" font-size="20">{escape(line2)}</text>
''')

    parts.append(keypoint_bar(
        "ALU 负责把旧总和与新加数算在一起，寄存器把结果锁到下一拍，反馈才不会在同一拍里打转。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 2：三拍算出 2 + 3 + 4（GIF 母版 SVG，元素带 id 供逐帧更新）
# ---------------------------------------------------------------------------

BEAT_PROGRESS = [
    ("清 0", "x=88"),
    ("第 1 拍 +2", "x=322"),
    ("第 2 拍 +3", "x=556"),
    ("第 3 拍 +4", "x=790"),
]


def build_timing_svg() -> str:
    parts = [svg_open(
        "累加器怎样三拍算出 2 + 3 + 4",
        "先把累加器清成 0，随后三拍分别送入加数 2、3、4；每一拍 ALU 先用当前总和与加数算出结果，上升沿再把结果写入累加器，三拍后得到 9。",
    )]
    parts.append(header_block(
        "累加器怎样三拍算出 2 + 3 + 4",
        "先清 0，之后每拍送进一个加数：边沿之间 ALU 先算稳，上升沿到来累加器才换新值。",
    ))

    # 动态步骤说明条
    parts.append(f'''
  <rect id="banner-bg" x="54" y="142" width="1564" height="56" rx="14" fill="{BLUE_BG_SOFT}" stroke="{BLUE_BORDER}" stroke-width="1.6"/>
  <rect id="banner-pill-bg" x="72" y="154" width="224" height="32" rx="9" fill="{BLUE}"/>
  <text id="banner-pill" x="184" y="177" class="cn" fill="#FFFFFF" font-size="20" font-weight="700" text-anchor="middle">准备清 0</text>
  <text id="banner-text" x="318" y="179" class="cn navy" font-size="24">先把累加器清成 0，之后每一拍送进一个加数</text>
''')

    # 左侧面板：数据通路实况
    parts.append(f'''
  <rect x="54" y="218" width="984" height="560" rx="20" fill="#FFFFFF" stroke="#D9E2F0" stroke-width="1.8"/>
  <text x="82" y="256" class="cn" fill="{BLUE_MID}" font-size="20" font-weight="700">数据通路实况</text>
  <line x1="830" y1="250" x2="862" y2="250" stroke="{BLUE}" stroke-width="3.2" stroke-linecap="round"/>
  <text x="872" y="256" class="cn muted" font-size="18">数据</text>
  <line x1="936" y1="250" x2="968" y2="250" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/>
  <text x="978" y="256" class="cn muted" font-size="18">时钟</text>

  <!-- 新加数卡 -->
  <rect x="82" y="342" width="176" height="136" rx="16" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="2.2"/>
  <text x="170" y="380" class="cn" fill="{BLUE_TEXT}" font-size="21" font-weight="700" text-anchor="middle">新加数 B</text>
  <rect x="106" y="396" width="128" height="62" rx="10" fill="#FFFFFF"/>
  <text id="b-value" x="170" y="442" class="mono navy" font-size="38" font-weight="750" text-anchor="middle">—</text>

  <!-- B 端输入线 -->
  <path d="M262 410H384" fill="none" stroke="{BLUE}" stroke-width="3.2" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text id="b-wire-label" x="323" y="396" class="mono" fill="{BLUE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">B = —</text>

  <!-- ALU -->
  <rect x="390" y="318" width="250" height="184" rx="20" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2.4"/>
  <text x="515" y="362" class="mono navy" font-size="32" font-weight="750" text-anchor="middle">ALU</text>
  <rect x="412" y="384" width="206" height="64" rx="12" fill="#FFFFFF" stroke="{ORANGE_BRIGHT}" stroke-width="1.6"/>
  <text id="alu-expr" x="515" y="426" class="mono navy" font-size="24" font-weight="700" text-anchor="middle">等待加数</text>
  <text id="alu-note" x="515" y="482" class="cn" fill="{ORANGE_TEXT}" font-size="18" text-anchor="middle">先清 0，再开始加</text>

  <!-- 结果到 D 的连线 -->
  <path id="d-wire" d="M644 350H754" fill="none" stroke="{BLUE}" stroke-width="3.2" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text id="d-wire-label" x="699" y="336" class="mono" fill="{BLUE_TEXT}" font-size="20" font-weight="700" text-anchor="middle">D = —</text>

  <!-- 时钟状态与 CLK 线 -->
  <rect id="clk-pill-bg" x="770" y="262" width="230" height="42" rx="10" fill="{ORANGE_BG_DEEP}" stroke="{ORANGE}" stroke-width="1.6"/>
  <path id="clk-wave" d="M786 291H798V275H810" fill="none" stroke="{ORANGE}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
  <text id="clk-label" x="906" y="290" class="cn" fill="{ORANGE_TEXT}" font-size="18" font-weight="700" text-anchor="middle">CLK 低电平 · 保持</text>
  <path d="M885 306V314" fill="none" stroke="{ORANGE}" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrow-orange)"/>

  <!-- 累加器（寄存器） -->
  <rect id="acc-box" x="760" y="318" width="250" height="184" rx="20" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="2.4"/>
  <text x="885" y="360" class="cn" fill="{GREEN}" font-size="26" font-weight="700" text-anchor="middle">累加器 Q</text>
  <rect id="acc-value-bg" x="784" y="378" width="202" height="74" rx="12" fill="#FFFFFF" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text id="acc-q" x="885" y="430" class="mono navy" font-size="36" font-weight="750" text-anchor="middle">Q = 0</text>
  <text x="885" y="482" class="cn" fill="{GREEN}" font-size="18" text-anchor="middle">当前保存的总和</text>

  <!-- 反馈线：当前总和送回 A -->
  <path d="M885 502V594Q885 610 869 610H466Q450 610 450 594V506" fill="none" stroke="{BLUE}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow-blue)"/>
  <rect x="540" y="588" width="250" height="44" rx="10" fill="#FFFFFF" stroke="{BLUE_DIV}" stroke-width="1.5"/>
  <text id="fb-label" x="665" y="618" class="cn navy" font-size="20" font-weight="700" text-anchor="middle">A = 0（当前总和）</text>

  <!-- 底部拍次进度条 -->
''')

    for i, (label, xattr) in enumerate(BEAT_PROGRESS):
        x = int(xattr.split("=")[1])
        parts.append(f'''  <rect id="prog-bg-{i}" x="{x}" y="664" width="200" height="62" rx="12" fill="#FFFFFF" stroke="{BLUE_DIV}" stroke-width="1.8"/>
  <text id="prog-text-{i}" x="{x + 100}" y="703" class="cn navy" font-size="22" font-weight="700" text-anchor="middle">{escape(label)}</text>
''')
        if i < 3:
            ax = x + 204
            parts.append(f'  <path d="M{ax} 695H{ax + 26}" fill="none" stroke="{BLUE_MID}" stroke-width="2.5" stroke-linecap="round" marker-end="url(#arrow-step)"/>\n')

    # 右侧面板：章节表格可视化
    parts.append(f'''
  <rect x="1062" y="218" width="556" height="560" rx="20" fill="#FFFFFF" stroke="#D9E2F0" stroke-width="1.8"/>
  <text x="1340" y="258" class="cn navy" font-size="24" font-weight="700" text-anchor="middle">每一拍的交接记录</text>
  <text x="1136" y="302" class="cn muted" font-size="19" font-weight="700" text-anchor="middle">时钟边沿</text>
  <text x="1254" y="302" class="cn muted" font-size="19" font-weight="700" text-anchor="middle">新加数</text>
  <text x="1392" y="302" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">ALU 计算</text>
  <text x="1538" y="302" class="cn" fill="{GREEN}" font-size="19" font-weight="700" text-anchor="middle">边沿后 Q</text>
  <line x1="1084" y1="316" x2="1596" y2="316" stroke="#D9E2F0" stroke-width="1.5"/>

  <rect id="init-row-bg" x="1078" y="330" width="524" height="54" rx="12" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text id="init-row-text" x="1340" y="365" class="cn navy" font-size="21" font-weight="700" text-anchor="middle">起始：累加器清成 0（Q = 0）</text>
''')

    rows = [
        (1, "第 1 拍", "2", "0 + 2", "2", 400),
        (2, "第 2 拍", "3", "2 + 3", "5", 494),
        (3, "第 3 拍", "4", "5 + 4", "9", 588),
    ]
    for idx, beat, b, expr, q, y in rows:
        cy = y + 48
        parts.append(f'''  <rect id="row-bg-{idx}" x="1078" y="{y}" width="524" height="78" rx="12" fill="{BG}" stroke="{BLUE_DIV}" stroke-width="1.6"/>
  <text id="row-beat-{idx}" x="1136" y="{cy}" class="cn navy" font-size="22" font-weight="700" text-anchor="middle">{beat}</text>
  <text id="row-b-{idx}" x="1254" y="{cy}" class="mono navy" font-size="25" font-weight="700" text-anchor="middle">{b}</text>
  <text id="row-expr-{idx}" x="1392" y="{cy}" class="mono navy" font-size="24" font-weight="700" text-anchor="middle">{expr}</text>
  <text id="row-q-{idx}" x="1538" y="{cy}" class="mono navy" font-size="26" font-weight="750" text-anchor="middle">{q}</text>
''')

    parts.append(f'''
  <rect id="result-box" x="1078" y="690" width="524" height="62" rx="12" fill="{BLUE_BG_SOFT}" stroke="{BLUE_DIV}" stroke-width="1.6"/>
  <text id="result-text" x="1340" y="730" class="cn navy" font-size="22" font-weight="700" text-anchor="middle">目标：2 + 3 + 4 = 9</text>
''')

    parts.append(keypoint_bar(
        "一拍算一步，三步得到 9。中间结果 5 被寄存器稳稳留下，不会随着输入变化而在半路消失。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


# ---------------------------------------------------------------------------
# 图 3：过去开始影响现在（时序逻辑 vs 组合逻辑，静态 PNG）
# ---------------------------------------------------------------------------

def build_compare_svg() -> str:
    parts = [svg_open(
        "同样输入 3，为什么得到 5 和 10？",
        "同样是输入 3，累加器原来保存 2 时得到 5，原来保存 7 时得到 10；时序逻辑输出取决于当前输入与过去状态，组合逻辑只取决于当前输入。",
    )]
    parts.append(header_block(
        "同样输入 3，为什么得到 5 和 10？",
        "因为累加器里装着不同的过去——时序逻辑的输出，同时取决于当前输入和过去状态。",
    ))

    scenarios = [
        (54, "情形一：累加器原来装着 2", "2", "5", "Q(t+1) = Q(t) + B = 2 + 3 = 5", "输入同样是 3，因为过去是 2，所以这次得到 5。"),
        (852, "情形二：累加器原来装着 7", "7", "10", "Q(t+1) = Q(t) + B = 7 + 3 = 10", "输入同样是 3，只因为过去是 7，这次就得到 10。"),
    ]
    for x, head, prev, out, formula, note in scenarios:
        parts.append(f'''
  <rect x="{x}" y="162" width="766" height="368" rx="20" fill="#FFFFFF" stroke="{GREEN_BORDER}" stroke-width="2"/>
  <rect x="{x + 28}" y="184" width="430" height="42" rx="10" fill="{GREEN_BG}"/>
  <text x="{x + 44}" y="213" class="cn" fill="{GREEN}" font-size="24" font-weight="700">{escape(head)}</text>

  <!-- 过去状态 -->
  <rect x="{x + 34}" y="252" width="190" height="96" rx="14" fill="{GREEN_BG}" stroke="{GREEN_BORDER}" stroke-width="1.8"/>
  <text x="{x + 129}" y="284" class="cn" fill="{GREEN}" font-size="19" font-weight="700" text-anchor="middle">过去状态 Q(t)</text>
  <text x="{x + 129}" y="332" class="mono navy" font-size="40" font-weight="750" text-anchor="middle">{prev}</text>

  <text x="{x + 256}" y="316" class="mono navy" font-size="36" font-weight="700" text-anchor="middle">+</text>

  <!-- 当前输入 -->
  <rect x="{x + 288}" y="252" width="170" height="96" rx="14" fill="{BLUE_BG}" stroke="{BLUE}" stroke-width="1.8"/>
  <text x="{x + 373}" y="284" class="cn" fill="{BLUE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">当前输入 B</text>
  <text x="{x + 373}" y="332" class="mono navy" font-size="40" font-weight="750" text-anchor="middle">3</text>

  <!-- 计算箭头 -->
  <path d="M{ x + 476 } 300H{ x + 534 }" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" marker-end="url(#arrow-blue)"/>
  <text x="{x + 505}" y="286" class="cn muted" font-size="18" text-anchor="middle">ALU</text>

  <!-- 结果 -->
  <rect x="{x + 542}" y="246" width="190" height="108" rx="14" fill="{ORANGE_BG}" stroke="{ORANGE}" stroke-width="2"/>
  <text x="{x + 637}" y="278" class="cn" fill="{ORANGE_TEXT}" font-size="19" font-weight="700" text-anchor="middle">新输出 Q(t+1)</text>
  <text x="{x + 637}" y="330" class="mono" fill="{ORANGE_TEXT}" font-size="42" font-weight="750" text-anchor="middle">{out}</text>

  <rect x="{x + 34}" y="382" width="698" height="50" rx="10" fill="{BLUE_BG_SOFT}"/>
  <text x="{x + 383}" y="415" class="mono navy" font-size="23" font-weight="700" text-anchor="middle">{escape(formula)}</text>
  <text x="{x + 383}" y="476" class="cn navy" font-size="22" text-anchor="middle">{escape(note)}</text>
''')

    # 中间细竖向虚线分隔（呼应基线）
    parts.append(f'  <line x1="836" y1="186" x2="836" y2="506" stroke="{BLUE_DIV}" stroke-width="1.8" stroke-dasharray="6 8"/>\n')

    # 下方对照卡：时序逻辑 vs 组合逻辑
    compare_cards = [
        (54, GREEN_BORDER, GREEN_BG, GREEN, "时序逻辑电路（sequential logic）",
         "输出取决于：当前输入 ＋ 过去状态",
         "典型代表：累加器（带寄存器的回路）",
         "电路有了“记忆”，过去的经历影响现在的反应", icon_reg),
        (852, ORANGE, ORANGE_BG, ORANGE_TEXT, "组合逻辑电路（combinational logic）",
         "输出取决于：只看当前输入",
         "典型代表：半加器、ALU",
         "输入相同，输出就相同，不管上一拍发生过什么", icon_alu),
    ]
    for x, border, bg_fill, color, title, l1, l2, l3, icon_fn in compare_cards:
        parts.append(f'''
  <rect x="{x}" y="562" width="766" height="222" rx="18" fill="{bg_fill}" stroke="{border}" stroke-width="2"/>
  {icon_fn(x + 58, 673)}
  <line x1="{x + 112}" y1="592" x2="{x + 112}" y2="754" stroke="{border}" stroke-width="1.5" opacity="0.55"/>
  <text x="{x + 136}" y="612" class="cn" fill="{color}" font-size="25" font-weight="700">{escape(title)}</text>
  <text x="{x + 136}" y="658" class="cn navy" font-size="22" font-weight="700">{escape(l1)}</text>
  <text x="{x + 136}" y="696" class="cn navy" font-size="21">{escape(l2)}</text>
  <text x="{x + 136}" y="734" class="cn muted" font-size="20">{escape(l3)}</text>
''')

    parts.append(keypoint_bar(
        "组合逻辑只看当下输入；时序逻辑还看寄存器记住的过去——累加器的“个性”正来自这份记忆。"
    ))
    parts.append("</svg>\n")
    return "".join(parts)


def main() -> None:
    (HERE / "累加器把结果接回来.svg").write_text(build_structure_svg(), encoding="utf-8")
    (HERE / "累加器三拍算出9.svg").write_text(build_timing_svg(), encoding="utf-8")
    (HERE / "同样的输入为什么结果不同.svg").write_text(build_compare_svg(), encoding="utf-8")
    print("SVG prototypes written to", HERE)


if __name__ == "__main__":
    main()
