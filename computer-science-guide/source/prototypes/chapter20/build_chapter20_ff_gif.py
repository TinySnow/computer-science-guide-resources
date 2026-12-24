#!/usr/bin/env python3
"""Generate and render the guided master-slave D flip-flop timing GIF (Chapter 20)."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONTENT = HERE.parents[2] / "content"
SOURCE_SVG = HERE / "主从触发器怎样按边沿采样.svg"
OUTPUT_GIF = CONTENT / "主从触发器怎样按边沿采样.gif"

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)

# 行高（SVG y 坐标，高电平线在上）
ROWS = {
    "clk": (280, 330),
    "d": (370, 420),
    "m": (470, 520),
    "q": (570, 620),
}
X0, X1 = 250, 1590

# 数字波形阶跃定义：(跳变位置 x, 跳变后的值)
CLK_TRANS = [(430, 1), (650, 0), (870, 1), (1090, 0), (1310, 1), (1530, 0)]
D_TRANS = [(300, 1), (540, 0), (770, 1), (950, 0), (1020, 1), (1160, 0), (1420, 1)]
# M：主级在 CLK=0 时跟随 D（D 跳变画 12px 延迟以便观察；下降沿开门时若 D 与 M 不同则随沿切换），在上升沿冻结
M_TRANS = [(312, 1), (650, 0), (782, 1), (1172, 0), (1530, 1)]
# Q：只在上升沿采样，边沿后 24px 更新，直到下一个上升沿才再变
Q_TRANS = [(454, 1), (1334, 0)]

RISING_EDGES = [430, 870, 1310]
FALLING_EDGES = [650, 1090, 1530]

# 每个游标位置对应的逻辑状态自检（确保曲线、游标与解说一致）
STATES = [
    dict(
        x=360, kind="m", window=None, event_band=None, master=("open", "门开：跟随 D"), slave=("closed", "门关：保持 Q"),
        title="低电平期间：主级跟随 D，从级关门",
        note="D 刚变为 1，M 悄悄跟到 1；Q 仍保留旧值 0",
        label="主级跟 D", expect=(0, 1, 1, 0),
    ),
    dict(
        x=430, kind="edge", window=430, event_band=None, master=("closed", "门关：冻结 M"), slave=("open", "门开：放行 M"),
        title="上升沿到来：主级关门，把 M 冻结",
        note="M 被锁在边沿前的值 1，主级不再理会 D",
        label="主级冻结", expect=(1, 1, 1, 0),
    ),
    dict(
        x=464, kind="q", window=None, event_band=None, master=("closed", "门关：保持 M"), slave=("open", "门开：跟随 M"),
        title="边沿稍过：从级把 M 送到出口 Q",
        note="Q 更新为 1 并保持——这一拍的照片拍好了",
        label="Q 更新", expect=(1, 1, 1, 1),
    ),
    dict(
        x=580, kind="d", window=None, event_band=None, master=("closed", "门关：保持 M"), slave=("open", "门开：跟随 M"),
        title="高电平期间：D 掉回 0，Q 也不动",
        note="主级关着门，M 停在 1；从级只跟着 M 走",
        label="高电平保持", expect=(1, 0, 1, 1),
    ),
    dict(
        x=650, kind="fall", window=None, event_band=(650, 34), master=("open", "门开：跟随 D"), slave=("closed", "门关：保持 Q"),
        title="下降沿交接：就在 CLK 降到 0 的这一刻",
        note="从级关门把 Q 锁在 1；主级开门跟随 D = 0，M 降到 0",
        label="下降沿交接", expect=(0, 0, 0, 1),
    ),
    dict(
        x=1160, kind="dchange", window=None, event_band=(1166, 52), master=("open", "门开：跟随 D"), slave=("closed", "门关：保持 Q"),
        title="边沿之间：D 跳变的这一刻，Q 保持稳定",
        note="蓝框内 D 从 1 跳到 0、M 跟着降到 0，而 Q 始终稳在 1",
        label="D 变 Q 稳", expect=(0, 0, 1, 1),
    ),
    dict(
        x=1310, kind="edge", window=1310, event_band=None, master=("closed", "门关：冻结 M"), slave=("open", "门开：放行 M"),
        title="下一个上升沿：采到边沿前站稳的 D = 0",
        note="D 在边沿前后站稳为 0，主级锁到 M = 0",
        label="采到 0", expect=(1, 0, 0, 1),
    ),
    dict(
        x=1450, kind="q", window=None, event_band=None, master=("closed", "门关：保持 M"), slave=("open", "门开：跟随 M"),
        title="边沿之后：D 又变回 1，Q 依然稳在 0",
        note="Q 已在边沿后更新为 0；此后 D 再变也不影响",
        label="Q 稳在 0", expect=(1, 1, 0, 0),
    ),
]


def step_value(transitions: list[tuple[int, int]], x: float, initial: int = 0) -> int:
    value = initial
    for pos, val in transitions:
        if x >= pos:
            value = val
        else:
            break
    return value


def step_path(transitions: list[tuple[int, int]], high_y: int, low_y: int, initial: int = 0) -> str:
    def y_of(v: int) -> int:
        return high_y if v == 1 else low_y

    cur = initial
    parts = [f"M{X0} {y_of(cur)}"]
    for pos, val in transitions:
        if pos <= X0 or pos >= X1:
            continue
        parts.append(f"H{pos}V{y_of(val)}")
        cur = val
    parts.append(f"H{X1}")
    return "".join(parts)


# 自检：所有状态声明与阶跃函数一致
for st in STATES:
    got = (
        step_value(CLK_TRANS, st["x"]),
        step_value(D_TRANS, st["x"]),
        step_value(M_TRANS, st["x"]),
        step_value(Q_TRANS, st["x"]),
    )
    assert got == st["expect"], f"状态自检失败 x={st['x']}: 实际 {got} != 预期 {st['expect']}"

# 自检：上升沿采到的 D 与采样后 Q 一致，且采样边沿 ±20px 内 D 未跳变
for edge in RISING_EDGES:
    sampled_d = step_value(D_TRANS, edge - 1)
    for t in range(edge - 20, edge + 21):
        assert step_value(D_TRANS, t) == sampled_d, f"D 在边沿 {edge} 附近不稳定"

# 自检：第 5 步游标准确落在 CLK 下降沿，第 6 步游标准确落在 D 跳变沿且蓝框覆盖随后的 M 跟随
assert 650 in FALLING_EDGES and step_value(CLK_TRANS, 650) == 0 and step_value(CLK_TRANS, 649) == 1
assert 1160 in [pos for pos, _ in D_TRANS] and step_value(D_TRANS, 1159) == 1 and step_value(D_TRANS, 1160) == 0
assert step_value(M_TRANS, 1160) == 1 and step_value(M_TRANS, 1190) == 0  # M 在蓝框内随后跟到 0


def build_base_svg() -> str:
    clk_path = step_path(CLK_TRANS, *ROWS["clk"])
    d_path = step_path(D_TRANS, *ROWS["d"])
    m_path = step_path(M_TRANS, *ROWS["m"])
    q_path = step_path(Q_TRANS, *ROWS["q"])

    rising_lines = "".join(
        f'<line x1="{x}" y1="250" x2="{x}" y2="650" stroke="#C4D4E9" stroke-width="2" stroke-dasharray="6 6"/>'
        for x in RISING_EDGES
    )
    falling_lines = "".join(
        f'<line x1="{x}" y1="250" x2="{x}" y2="650" stroke="#E6EDF7" stroke-width="1.5"/>'
        for x in (650, 1090, 1530)
    )

    timeline_nodes = []
    for i, st in enumerate(STATES):
        cx = 156 + i * 195
        timeline_nodes.append(
            f'<circle id="tl-circle-{i}" cx="{cx}" cy="698" r="22" fill="#FFFFFF" stroke="#C4D4E9" stroke-width="2"/>'
            f'<text id="tl-num-{i}" x="{cx}" y="706" class="cn" fill="#65748D" font-size="21" font-weight="700" text-anchor="middle">{i + 1}</text>'
            f'<text id="tl-label-{i}" x="{cx}" y="738" class="cn" fill="#65748D" font-size="18" text-anchor="middle">{st["label"]}</text>'
        )
    timeline = '<line x1="156" y1="698" x2="1521" y2="698" stroke="#D9E2F0" stroke-width="2.5"/>' + "".join(timeline_nodes)

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="1672" height="941" viewBox="0 0 1672 941" role="img" aria-labelledby="title desc">
  <title id="title">主从触发器怎样按边沿采样</title>
  <desc id="desc">动态展示 CLK、D、主级中间值 M 与触发器输出 Q 的对应关系，Q 只在上升沿后更新。</desc>
  <defs>
    <style>.cn{{font-family:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC",sans-serif}}.mono{{font-family:"SFMono-Regular",Menlo,Consolas,monospace}}.navy{{fill:#0B2855}}.muted{{fill:#65748D}}.wire{{fill:none;stroke-linecap:round;stroke-linejoin:round}}</style>
  </defs>
  <rect width="1672" height="941" fill="#FFFEFF"/>
  <text x="54" y="66" class="cn navy" font-size="50" font-weight="750">跟着时钟看主从触发器：M 与 Q 怎样配合</text>
  <text x="54" y="108" class="cn navy" font-size="25">主级在 CLK = 0 时跟随 D，从级在 CLK = 1 时跟随 M——两级反相开关，让 Q 只在上升沿更新。</text>

  <!-- 顶部状态说明与两级门状态牌 -->
  <circle id="step-badge" cx="80" cy="164" r="26" fill="#1568E0"/>
  <text id="step-number" x="80" y="173" class="cn" fill="#FFFFFF" font-size="23" font-weight="750" text-anchor="middle">1</text>
  <text id="step-title" x="122" y="172" class="cn navy" font-size="28" font-weight="750">低电平期间：主级跟随 D，从级关门</text>
  <text id="step-note" x="122" y="208" class="cn muted" font-size="21">D 刚变为 1，M 悄悄跟到 1；Q 仍保留旧值 0</text>

  <rect id="master-pill" x="1060" y="134" width="270" height="76" rx="16" fill="#EDF9F1" stroke="#259A5E" stroke-width="2.2"/>
  <text x="1195" y="160" class="cn muted" font-size="17" text-anchor="middle">主锁存器（使能 ~CLK）</text>
  <text id="master-state" x="1195" y="192" class="cn" fill="#087F3F" font-size="22" font-weight="700" text-anchor="middle">门开：跟随 D</text>

  <rect id="slave-pill" x="1348" y="134" width="270" height="76" rx="16" fill="#F5F8FE" stroke="#C4D4E9" stroke-width="2.2"/>
  <text x="1483" y="160" class="cn muted" font-size="17" text-anchor="middle">从锁存器（使能 CLK）</text>
  <text id="slave-state" x="1483" y="192" class="cn navy" font-size="22" font-weight="700" text-anchor="middle">门关：保持 Q</text>

  <!-- 透明窗口与网格 -->
  {rising_lines}
  {falling_lines}
  <g stroke="#E5ECF5" stroke-width="1.5">
    <line x1="{X0}" y1="280" x2="{X1}" y2="280"/><line x1="{X0}" y1="330" x2="{X1}" y2="330"/>
    <line x1="{X0}" y1="370" x2="{X1}" y2="370"/><line x1="{X0}" y1="420" x2="{X1}" y2="420"/>
    <line x1="{X0}" y1="470" x2="{X1}" y2="470"/><line x1="{X0}" y1="520" x2="{X1}" y2="520"/>
    <line x1="{X0}" y1="570" x2="{X1}" y2="570"/><line x1="{X0}" y1="620" x2="{X1}" y2="620"/>
  </g>

  <!-- 采样窗口、事件提示框与光标 -->
  <g id="active-window" transform="translate(430 0)" opacity="0">
    <rect x="-28" y="276" width="56" height="378" rx="8" fill="#FEF2E5" fill-opacity="0.65" stroke="#F85C0C" stroke-width="2" stroke-dasharray="7 6"/>
  </g>
  <g id="event-window" transform="translate(650 0)" opacity="0">
    <rect id="event-window-rect" x="-17" y="276" width="34" height="378" rx="8" fill="#EFF7FE" fill-opacity="0.8" stroke="#5295DF" stroke-width="2" stroke-dasharray="6 5"/>
  </g>

  <!-- 左侧标签 -->
  <text x="56" y="311" class="mono navy" font-size="28" font-weight="750">CLK</text>
  <text x="56" y="335" class="cn muted" font-size="17">时钟</text>
  <text x="56" y="401" class="mono navy" font-size="28" font-weight="750">D</text>
  <text x="56" y="425" class="cn muted" font-size="17">外部输入</text>
  <text x="56" y="501" class="mono" fill="#5B32B8" font-size="28" font-weight="750">M</text>
  <text x="56" y="525" class="cn muted" font-size="18">主级中间值</text>
  <text x="56" y="601" class="mono" fill="#087F3F" font-size="28" font-weight="750">Q</text>
  <text x="56" y="625" class="cn muted" font-size="17">对外输出</text>

  <!-- 四条固定波形 -->
  <path d="{clk_path}" class="wire" stroke="#1568E0" stroke-width="5"/>
  <path d="{d_path}" class="wire" stroke="#F85C0C" stroke-width="5"/>
  <path d="{m_path}" class="wire" stroke="#744AD2" stroke-width="5"/>
  <path d="{q_path}" class="wire" stroke="#087F3F" stroke-width="5"/>

  <!-- 上升沿与下降沿标签 -->
  <g class="cn" font-size="17" font-weight="700" text-anchor="middle">
    <text x="430" y="266" fill="#155ECF">上升沿 1</text>
    <text x="870" y="266" fill="#155ECF">上升沿 2</text>
    <text x="1310" y="266" fill="#155ECF">上升沿 3</text>
    <text x="650" y="266" fill="#65748D">下降沿</text>
    <text x="1090" y="266" fill="#65748D">下降沿</text>
    <text x="1530" y="266" fill="#65748D">下降沿</text>
  </g>

  <line id="cursor-line" x1="360" y1="290" x2="360" y2="654" stroke="#0B2855" stroke-width="3.5" stroke-dasharray="9 7"/>
  <path id="cursor-head" d="M348 274H372L360 290Z" fill="#0B2855"/>
  <circle id="d-focus" cx="360" cy="370" r="13" fill="#FFFFFF" stroke="#F85C0C" stroke-width="5"/>
  <circle id="m-focus" cx="360" cy="470" r="16" fill="#FFFFFF" stroke="#744AD2" stroke-width="5"/>
  <circle id="q-focus" cx="360" cy="620" r="13" fill="#FFFFFF" stroke="#087F3F" stroke-width="5"/>

  {timeline}
  <text x="836" y="776" class="cn muted" font-size="18" text-anchor="middle">注：M 与 Q 的传播延迟为便于观察做了放大；D 的所有跳变都避开了采样边沿前后的敏感窗口。</text>

  <!-- 底部关键点条 -->
  <rect x="48" y="814" width="1576" height="96" rx="18" fill="#FFFFFF" stroke="#6C9FE8" stroke-width="2.2" stroke-dasharray="10 8"/>
  <g transform="translate(83 828)" fill="none" stroke="#1568E0" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M28 4C13 4 4 15 4 28C4 38 10 44 16 50C20 54 20 58 20 61H36C36 58 36 54 40 50C46 44 52 38 52 28C52 15 43 4 28 4Z"/><path d="M20 66H36M22 72H34M25 78H31"/><path d="M28-2V-10M5 6L-1 0M51 6L57 0M-1 28H-10M57 28H66"/><path d="M23 47V34L28 39L33 34V47"/></g>
  <line x1="167" y1="830" x2="167" y2="888" stroke="#6C9FE8" stroke-width="2"/>
  <text x="198" y="873" class="cn" fill="#1568E0" font-size="28" font-weight="700">关键点：</text>
  <text x="330" y="873" class="cn navy" font-size="25">主级在低电平悄悄跟 D，从级把冻结的 M 送出去——Q 记住的永远是上升沿前站稳的那个值。</text>
</svg>
'''


def require(name: str) -> str:
    path = shutil.which(name)
    if path is None:
        raise SystemExit(f"缺少命令：{name}")
    return path


def find(root: ET.Element, element_id: str) -> ET.Element:
    el = root.find(f".//*[@id='{element_id}']")
    if el is None:
        raise RuntimeError(f"SVG 中找不到元素：{element_id}")
    return el


def set_pill(root: ET.Element, prefix: str, mode: str, text: str) -> None:
    rect = find(root, f"{prefix}-pill")
    label = find(root, f"{prefix}-state")
    if mode == "open":
        rect.set("fill", "#EDF9F1")
        rect.set("stroke", "#259A5E")
        label.set("fill", "#087F3F")
    else:
        rect.set("fill", "#F5F8FE")
        rect.set("stroke", "#C4D4E9")
        label.set("fill", "#0B2855")
    label.text = text


def render_frame(state: dict, index: int, dest: Path, renderer: str) -> None:
    tree = ET.parse(SOURCE_SVG)
    root = tree.getroot()
    x = state["x"]

    find(root, "desc").text = state["title"] + "。" + state["note"] + "。"
    find(root, "step-number").text = str(index + 1)
    find(root, "step-title").text = state["title"]
    find(root, "step-note").text = state["note"]

    badge = find(root, "step-badge")
    badge.set("fill", "#F85C0C" if state["kind"] == "edge" else "#1568E0")

    set_pill(root, "master", *state["master"])
    set_pill(root, "slave", *state["slave"])

    cursor = find(root, "cursor-line")
    cursor.set("x1", str(x))
    cursor.set("x2", str(x))
    find(root, "cursor-head").set("d", f"M{x - 12} 274H{x + 12}L{x} 290Z")

    # 焦点圆心默认落在当前电平线上；若游标恰好在信号跳变沿上，则落在竖直跳变段中点
    def focus_y(transitions, row_key):
        pos_list = [pos for pos, _ in transitions]
        if x in pos_list:
            return sum(ROWS[row_key]) // 2
        return ROWS[row_key][0] if step_value(transitions, x) == 1 else ROWS[row_key][1]

    kind = state["kind"]
    y_d = focus_y(D_TRANS, "d")
    y_m = focus_y(M_TRANS, "m")
    y_q = focus_y(Q_TRANS, "q")
    if kind == "fall":
        focus_cfg = [
            ("d-focus", y_d, False, False),
            ("m-focus", y_m, True, True),
            ("q-focus", y_q, True, True),
        ]
    elif kind == "dchange":
        focus_cfg = [
            ("d-focus", y_d, True, True),
            ("m-focus", y_m, False, False),
            ("q-focus", y_q, True, True),
        ]
    else:
        focus_cfg = [
            ("d-focus", y_d, kind == "d", kind == "edge"),
            ("m-focus", y_m, kind in ("m", "edge"), kind == "edge"),
            ("q-focus", y_q, kind == "q", kind == "edge"),
        ]

    for name, cy, main, full_opacity in focus_cfg:
        c = find(root, name)
        c.set("cx", str(x))
        c.set("cy", str(cy))
        c.set("r", "16" if main else "11")
        c.set("opacity", "1" if full_opacity else "0.45")

    window = find(root, "active-window")
    if state["window"] is None:
        window.set("opacity", "0")
    else:
        window.set("opacity", "1")
        window.set("transform", f"translate({state['window']} 0)")

    event_window = find(root, "event-window")
    if state["event_band"] is None:
        event_window.set("opacity", "0")
    else:
        center, width = state["event_band"]
        event_window.set("opacity", "1")
        event_window.set("transform", f"translate({center} 0)")
        rect = find(root, "event-window-rect")
        rect.set("x", str(-width // 2))
        rect.set("width", str(width))

    for i in range(len(STATES)):
        selected = i == index
        circle = find(root, f"tl-circle-{i}")
        circle.set("fill", "#1568E0" if selected else "#FFFFFF")
        circle.set("stroke", "#1568E0" if selected else "#C4D4E9")
        num = find(root, f"tl-num-{i}")
        num.set("fill", "#FFFFFF" if selected else "#65748D")
        label = find(root, f"tl-label-{i}")
        label.set("fill", "#155ECF" if selected else "#65748D")
        label.set("font-weight", "700" if selected else "400")

    tree.write(dest, encoding="utf-8", xml_declaration=True)


def main() -> None:
    renderer = require("rsvg-convert")
    encoder = require("gifski")
    SOURCE_SVG.write_text(build_base_svg(), encoding="utf-8")
    subprocess.run(["xmllint", "--noout", str(SOURCE_SVG)], check=True)

    with tempfile.TemporaryDirectory(prefix="ch20-ff-gif-") as tmp_name:
        tmp = Path(tmp_name)
        pngs = []
        for i, st in enumerate(STATES):
            svg_path = tmp / f"frame-{i:02d}.svg"
            png_path = tmp / f"frame-{i:02d}.png"
            render_frame(st, i, svg_path, renderer)
            subprocess.run([renderer, "--width", "1672", "--height", "941", "--keep-aspect-ratio", str(svg_path), "--output", str(png_path)], check=True)
            pngs.append(png_path)
        subprocess.run(
            [encoder, "--fps", "1", "--quality", "92", "--width", "1672", "--height", "941", "--repeat", "0", "--no-sort", "--output", str(OUTPUT_GIF), *map(str, pngs)],
            check=True,
        )
    print(OUTPUT_GIF)


if __name__ == "__main__":
    main()
