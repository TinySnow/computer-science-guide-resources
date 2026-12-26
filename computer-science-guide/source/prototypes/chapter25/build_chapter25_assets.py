#!/usr/bin/env python3
"""Render Chapter 25 PNGs, build the 4-beat divider GIF, and audit SVG layout."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import ImageFont

import generate_chapter25_svgs as gen

HERE = Path(__file__).resolve().parent
CONTENT = HERE.parents[2] / "content" / "计算机组成原理" / "chapter25"

NAVY = "#0B2855"
BLUE = "#1568E0"
BLUE_BORDER = "#6C9FE8"
BLUE_BG = "#EFF7FE"
BLUE_BG_SOFT = "#F5F8FE"
LINE_DIV = "#D9E2F0"
MUTED = "#65748D"
GREEN = "#087F3F"
GREEN_BORDER = "#259A5E"
GREEN_BG_SOFT = "#EDF9F1"
ORANGE = "#E46420"
ORANGE_TEXT = "#C84500"
PURPLE = "#744AD2"

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)

STATIC_TARGETS = [
    ("二进制长除法怎样一位定商.svg", "二进制长除法怎样一位定商.png"),
    ("为什么借位线就是商位.svg", "为什么借位线就是商位.png"),
    ("试减失败余数怎么留.svg", "试减失败余数怎么留.png"),
    ("除法器的完整接线.svg", "除法器的完整接线.png"),
    ("除以0会怎样.svg", "除以0会怎样.png"),
]
GIF_BASENAME = "除法器四拍试减"
GIF_SVG = f"{GIF_BASENAME}.svg"
GIF_NAME = f"{GIF_BASENAME}.gif"


def trial_step(A: int, R: int, Q: int, D: int = 3) -> dict:
    """One restoring-division beat: 5-bit trial T = {R[3:0], A3}, T + (~D5) + 1."""
    d5 = D & 0x1F
    comp = (d5 ^ 0x1F) + 1  # 5-bit two's complement of D (mod 32); for D=3 -> 29
    T = ((R & 0xF) << 1) | ((A >> 3) & 1)
    full = T + comp
    C = (full >> 5) & 1
    S = full & 0x1F
    R_next = S if C else T
    Q_next = ((Q << 1) | C) & 0xF
    A_next = ((A << 1) & 0xF)
    return dict(A=A, R=R, Q=Q, T=T, C=C, S=S, comp=comp & 0x1F,
                R_next=R_next, Q_next=Q_next, A_next=A_next)


def build_frames() -> list[dict]:
    frames: list[dict] = []
    A, R, Q = 0b1101, 0, 0
    frames.append(dict(
        kind="init", beat=0, state=dict(A=A, R=R, Q=Q), step=trial_step(A, R, Q),
        pill="装入完成 · 准备第 1 拍",
        banner="已装入 A = 1101、D = 0011，R 与 Q 清 0；接下来进入四拍试减",
        fsm_now="状态机：准备第 1 拍",
    ))
    for beat in range(1, 5):
        step = trial_step(A, R, Q)
        assert step["T"] == [1, 3, 0, 1][beat - 1], (beat, step)
        assert step["C"] == [0, 1, 0, 0][beat - 1], (beat, step)
        assert step["Q_next"] == [0, 1, 2, 4][beat - 1], (beat, step)
        assert step["R_next"] == [1, 0, 0, 1][beat - 1], (beat, step)
        before_banners = {
            1: "第 1 拍：带下 A₃=1 拼出 00001，加 11101 没有进位，商 0、留 00001",
            2: "第 2 拍：余数 00001 带下 1 拼出 00011，加 11101 刚好进位，商 1、差 00000",
            3: "第 3 拍：带下 A₃=0 拼出 00000，没有进位，商 0、余数留 00000",
            4: "第 4 拍：带下 A₃=1 拼出 00001，没有进位，商 0、余数留 00001",
        }
        frames.append(dict(
            kind="before", beat=beat, state=dict(A=A, R=R, Q=Q), step=step,
            pill=f"第 {beat} 拍 · 边沿前",
            banner=before_banners[beat],
            fsm_now=f"状态机：计算第 {beat} / 4 拍",
        ))
        A, R, Q = step["A_next"], step["R_next"], step["Q_next"]
        after_banners = {
            1: "第 1 个上升沿：Q 收下 0、R 收下 00001，A 左移成 1010",
            2: "第 2 个上升沿：Q 收下 1 变成 0001、R 收下 00000，A 左移成 0100",
            3: "第 3 个上升沿：Q 收下 0 变成 0010、R 保持 00000，A 左移成 1000",
            4: "第 4 个上升沿：Q 收下 0 变成 0100（4）、R 留 00001（1），商与余数就位",
        }
        frames.append(dict(
            kind="after", beat=beat, state=dict(A=A, R=R, Q=Q), step=step,
            pill=(f"第 {beat} 拍 · 上升沿后" if beat < 4 else "四拍完成 · 商 4 余 1"),
            banner=after_banners[beat],
            fsm_now=(f"状态机：已完成第 {beat} / 4 拍" if beat < 4 else "状态机：四拍完成 · 停机"),
        ))
    return frames


FRAMES = build_frames()


def verify_model() -> None:
    assert FRAMES[-1]["state"] == dict(A=0, R=1, Q=4), FRAMES[-1]["state"]
    assert 3 * FRAMES[-1]["state"]["Q"] + FRAMES[-1]["state"]["R"] == 13
    # 正文表格核对（带下位、试减数、进位、商、余数）
    expected = [
        (1, 1, 0), (1, 3, 1), (0, 0, 0), (1, 1, 0),
    ]
    for beat, (brought, T, C) in enumerate(expected, 1):
        f = next(x for x in FRAMES if x["kind"] == "before" and x["beat"] == beat)
        assert ((f["state"]["A"] >> 3) & 1) == brought
        assert f["step"]["T"] == T and f["step"]["C"] == C
    # 思考题 2 自检（不画在题目之前）：1110 ÷ 0011 = 14 ÷ 3 = 4 余 2
    A2, R2, Q2 = 0b1110, 0, 0
    for _ in range(4):
        s = trial_step(A2, R2, Q2)
        A2, R2, Q2 = s["A_next"], s["R_next"], s["Q_next"]
    assert (Q2, R2) == (4, 2), (Q2, R2)
    # 除以 0：D=0 时 comp=0，C 恒 1（T + 32 必有进位），四拍后 Q=1111、R=13
    A0, R0, Q0 = 0b1101, 0, 0
    for _ in range(4):
        s = trial_step(A0, R0, Q0, D=0)
        assert s["comp"] == 0 and s["C"] == 1 and s["S"] == s["T"]
        A0, R0, Q0 = s["A_next"], s["R_next"], s["Q_next"]
    assert (Q0, R0) == (0b1111, 0b01101), (Q0, R0)
    print("Model verification passed (13÷3 table, Q2 arithmetic, divide-by-zero).")


def require(name: str) -> str:
    command = shutil.which(name)
    if command is None:
        raise SystemExit(f"缺少命令：{name}")
    return command


def find(root: ET.Element, element_id: str) -> ET.Element:
    element = root.find(f".//*[@id='{element_id}']")
    if element is None:
        raise RuntimeError(f"SVG 中找不到元素：{element_id}")
    return element


def set_text(root: ET.Element, element_id: str, text: str) -> None:
    find(root, element_id).text = text


def render_svg_file(source: Path, destination: Path, renderer: str) -> None:
    subprocess.run(
        [renderer, "--width", "1672", "--height", "941", "--keep-aspect-ratio",
         str(source), "--output", str(destination)],
        check=True,
    )


MENLO_PATH = "/System/Library/Fonts/Menlo.ttc"
PINGFANG_PATH = "/System/Library/AssetsV2/com_apple_MobileAsset_Font8/86ba2c91f017a3749571a82f2c6d890ac7ffb2fb.asset/AssetData/PingFang.ttc"
_FONT_CACHE: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


def font_for(cls: str, size: int) -> ImageFont.FreeTypeFont:
    key = ("mono" if "mono" in cls else "cn", size)
    if key not in _FONT_CACHE:
        path = MENLO_PATH if key[0] == "mono" else PINGFANG_PATH
        index = 0 if key[0] == "mono" else 3
        _FONT_CACHE[key] = ImageFont.truetype(path, size, index=index)
    return _FONT_CACHE[key]


def text_width(text: str, cls: str, size: int, bold: bool) -> float:
    if not text:
        return 0.0
    w = font_for(cls, size).getlength(text)
    return w * 1.06 if (bold and "mono" not in cls) else (w * 1.02 if bold else w)


def audit_root(root: ET.Element, label: str, strict_overlap: bool = True) -> int:
    ns = "{http://www.w3.org/2000/svg}"
    warnings: list[str] = []

    seen_ids: set[str] = set()
    for el in root.iter():
        eid = el.get("id")
        if eid:
            if eid in seen_ids:
                warnings.append(f"重复 id：{eid}")
            seen_ids.add(eid)

    boxes: list[tuple[float, float, float, float, str]] = []
    for el in root.iter(f"{ns}text"):
        x = float(el.get("x", "0"))
        y = float(el.get("y", "0"))
        cls = el.get("class", "")
        size = float(el.get("font-size", "20"))
        weight = el.get("font-weight", "400")
        bold = weight in ("700", "750") or (weight.isdigit() and int(weight) >= 600)
        anchor = el.get("text-anchor", "start")
        tspans = el.findall(f"{ns}tspan")
        if tspans:
            label_txt = "".join(tspans[0].itertext())
            body_txt = "".join(tspans[1].itertext()) if len(tspans) > 1 else ""
            dx = float(tspans[1].get("dx", "0")) if len(tspans) > 1 else 0.0
            w1 = text_width(label_txt, cls, size, True)
            w2 = text_width(body_txt, cls, size, False)
            left = x
            right = x + w1 + dx + w2
            content = label_txt + body_txt
            if right > 1600:
                warnings.append(f"关键点文字过宽 right={right:.1f}: {body_txt}")
        else:
            content = "".join(el.itertext()).strip()
            w = text_width(content, cls, size, bold)
            if anchor == "middle":
                left, right = x - w / 2, x + w / 2
            elif anchor == "end":
                left, right = x - w, x
            else:
                left, right = x, x + w
        if not content:
            continue
        top = y - 0.80 * size
        bottom = y + 0.20 * size
        if left < 38 or right > 1634 or top < 12 or bottom > 924:
            warnings.append(f"文字越出安全区 [{left:.0f},{top:.0f},{right:.0f},{bottom:.0f}]: {content}")
        boxes.append((left, top, right, bottom, content))

    if strict_overlap:
        for i in range(len(boxes)):
            l1, t1, r1, b1, s1 = boxes[i]
            for j in range(i + 1, len(boxes)):
                l2, t2, r2, b2, s2 = boxes[j]
                ox = min(r1, r2) - max(l1, l2)
                oy = min(b1, b2) - max(t1, t2)
                if ox > 3 and oy > 3:
                    warnings.append(f"文字重叠 ({ox:.0f}x{oy:.0f}px): [{s1}] <-> [{s2}]")

    for w in warnings:
        print(f"[WARN] ({label}) {w}")
    print(f"Audit {label}: {len(warnings)} warning(s), {len(boxes)} text nodes")
    return len(warnings)


def render_gif_state(index: int, destination: Path, renderer: str) -> int:
    s = FRAMES[index]
    tree = ET.parse(HERE / GIF_SVG)
    root = tree.getroot()
    st = s["state"]
    step = s["step"]
    kind = s["kind"]
    beat = s["beat"]
    is_after = kind == "after"
    accent = GREEN if is_after else BLUE

    find(root, "desc").text = s["pill"] + "。" + s["banner"] + "。"
    find(root, "banner-bg").set("fill", GREEN_BG_SOFT if is_after else BLUE_BG_SOFT)
    find(root, "banner-bg").set("stroke", GREEN_BORDER if is_after else BLUE_BORDER)
    find(root, "banner-pill-bg").set("fill", accent)
    set_text(root, "banner-pill", s["pill"])
    set_text(root, "banner-text", s["banner"])
    set_text(root, "fsm-state-tag", s["fsm_now"])

    # 三只寄存器当前保存的值
    a_str = f"{st['A']:04b}"
    r_str = f"{st['R']:05b}"
    q_str = f"{st['Q']:04b}"
    for idx in range(4):
        set_text(root, f"a-txt-{idx}", a_str[idx])
        set_text(root, f"q-txt-{idx}", q_str[idx])
        find(root, f"a-bg-{idx}").set("stroke", ORANGE if idx == 0 else GREEN_BORDER)
        find(root, f"a-bg-{idx}").set("stroke-width", "2.4" if idx == 0 else "1.5")
        find(root, f"q-bg-{idx}").set("stroke", PURPLE if idx == 3 else GREEN_BORDER)
        find(root, f"q-bg-{idx}").set("stroke-width", "2.4" if idx == 3 else "1.5")
    for idx in range(5):
        set_text(root, f"r-txt-{idx}", r_str[idx])

    # 上升沿后三只寄存器同步加粗外框
    find(root, "a-box").set("stroke-width", "3.0" if is_after else "2.2")
    find(root, "r-box").set("stroke-width", "3.0" if is_after else "2.2")
    find(root, "q-box").set("stroke-width", "3.0" if is_after else "2.2")

    # 试减区：before/init 显示本拍试减；after 显示刚完成的那一拍（留作核对）
    set_text(root, "trial-val", f"{step['T']:05b}")
    set_text(root, "sum-val", f"{step['C']} {step['S']:05b}")
    t_note = "（上一拍）" if is_after else ""
    set_text(root, "carry-tag", f"C = {step['C']}（{'够减' if step['C'] else '不够减'}）{t_note}")
    find(root, "carry-tag").set("fill", GREEN if step["C"] else ORANGE_TEXT)
    set_text(root, "mux-val", (f"已写回 R = {step['R_next']:05b}" if is_after else f"R ← {step['R_next']:05b}"))
    set_text(root, "mux-note", ("上升沿已更新 A、R、Q" if is_after else
                                ("C=1 → 1 号口差（00000）" if step["C"] else "C=0 → 0 号口 T（保住余数）")))
    find(root, "carry-box").set("stroke", GREEN if step["C"] else ORANGE)

    # 左下交接逻辑卡
    if is_after:
        set_text(root, "logic-formula", f"边沿后：A = {a_str}，R = {r_str}，Q = {q_str}")
        find(root, "logic-formula").set("font-size", "25")
        set_text(root, "logic-note1", (
            f"第 {beat} 拍完成：C = {step['C']} 已写入 Q 最低位，余数从选择器写回 R"
        ))
    else:
        set_text(root, "logic-formula", f"T = {step['T']:05b}，T + 11101 = {step['C']} {step['S']:05b}")
        find(root, "logic-formula").set("font-size", "28")
        set_text(root, "logic-note1", (
            f"C = {step['C']}：商填 {step['C']}、余数选 {step['R_next']:05b}，上升沿同步更新 A、R、Q"
        ))

    # 右侧表格行高亮
    for i in range(4):
        active_row = (beat - 1) if (beat > 0 and (is_after or kind == "before")) else -1
        find(root, f"row-bg-{i}").set("fill", BLUE_BG if i == active_row else "#FFFFFF")

    # 两步同步机制高亮
    for p in range(2):
        box = find(root, f"phase-box-{p}")
        txt = find(root, f"phase-txt-{p}")
        active = (p == 1) if is_after else (p == 0 and kind == "before")
        if active:
            box.set("fill", GREEN_BG_SOFT if p == 1 else BLUE_BG)
            box.set("stroke", GREEN_BORDER if p == 1 else BLUE)
            box.set("stroke-width", "2.6")
            txt.set("fill", GREEN if p == 1 else BLUE)
        else:
            box.set("fill", "#FFFFFF")
            box.set("stroke", LINE_DIV)
            box.set("stroke-width", "1.6")
            txt.set("fill", NAVY)

    set_text(root, "bottom-note-1", (
        "四拍结束：商 0100（4），余 1" if (is_after and beat == 4)
        else "除数 D = 0011，取反加 1 得 11101"
    ))
    set_text(root, "bottom-note-2", (
        "验算：3 × 4 + 1 = 13" if (is_after and beat == 4)
        else "验算：被除数 = 除数 × 商 + 余数"
    ))

    warning_count = audit_root(root, f"GIF frame {index} ({s['pill']})")
    with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as handle:
        temp_svg = Path(handle.name)
    try:
        tree.write(str(temp_svg), encoding="utf-8", xml_declaration=True)
        render_svg_file(temp_svg, destination, renderer)
    finally:
        temp_svg.unlink(missing_ok=True)
    return warning_count


def main() -> None:
    gen.main()
    renderer = require("rsvg-convert")
    encoder = require("gifski")
    xmllint = require("xmllint")

    CONTENT.mkdir(parents=True, exist_ok=True)
    verify_model()

    svg_names = [name for name, _ in STATIC_TARGETS] + [GIF_SVG]
    total_warnings = 0
    for svg_name in svg_names:
        p = HERE / svg_name
        subprocess.run([xmllint, "--noout", str(p)], check=True)
        tree = ET.parse(p)
        total_warnings += audit_root(tree.getroot(), svg_name)

    for src_name, out_name in STATIC_TARGETS:
        out_path = CONTENT / out_name
        render_svg_file(HERE / src_name, out_path, renderer)
        print("PNG:", out_path)

    preview_dir = Path("/tmp/ch25_frames")
    if preview_dir.exists():
        shutil.rmtree(preview_dir)
    preview_dir.mkdir(parents=True)

    with tempfile.TemporaryDirectory(prefix="ch25-div-gif-") as temp_name:
        temp = Path(temp_name)
        frames: list[Path] = []
        for index in range(len(FRAMES)):
            frame = temp / f"frame-{index:02d}.png"
            total_warnings += render_gif_state(index, frame, renderer)
            frames.append(frame)
            shutil.copyfile(frame, preview_dir / f"check-{index:02d}-beat{FRAMES[index]['beat']}-{FRAMES[index]['kind']}.png")

        subprocess.run(
            [encoder, "--fps", "0.55", "--quality", "90", "--width", "1672", "--height", "941",
             "--repeat", "0", "--no-sort", "--output", str(CONTENT / GIF_NAME), *map(str, frames)],
            check=True,
        )
        print("GIF:", CONTENT / GIF_NAME, "size:", (CONTENT / GIF_NAME).stat().st_size)
        print("Preview frames in:", preview_dir)

    print("Total layout warnings:", total_warnings)


if __name__ == "__main__":
    sys.exit(main())
