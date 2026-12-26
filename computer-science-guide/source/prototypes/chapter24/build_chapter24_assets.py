#!/usr/bin/env python3
"""Render Chapter 24 static PNGs, build the 4-beat multiplier GIF, and audit SVG layout."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import ImageFont

import generate_chapter24_svgs as gen

HERE = Path(__file__).resolve().parent
CONTENT = HERE.parents[2] / "content" / "计算机组成原理" / "chapter24"

NAVY = "#0B2855"
BLUE = "#1568E0"
BLUE_TEXT = "#155ECF"
BLUE_BORDER = "#6C9FE8"
BLUE_BG = "#EFF7FE"
BLUE_BG_SOFT = "#F5F8FE"
BLUE_DIV = "#C4D4E9"
LINE_DIV = "#D9E2F0"
MUTED = "#65748D"
GREEN = "#087F3F"
GREEN_BORDER = "#259A5E"
GREEN_BG = "#F0FAF3"
GREEN_BG_SOFT = "#EDF9F1"
ORANGE = "#E46420"
ORANGE_TEXT = "#C84500"
ORANGE_BG = "#FEF7F0"
PURPLE = "#744AD2"

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)

STATIC_TARGETS = [
    ("二进制竖式为什么要错开一位.svg", "二进制竖式为什么要错开一位.png"),
    ("固定导线怎样让数左移.svg", "固定导线怎样让数左移.png"),
    ("状态机怎样指挥乘法.svg", "状态机怎样指挥乘法.png"),
]
GIF_BASENAME = "乘法器四拍边移边加"
GIF_SVG = f"{GIF_BASENAME}.svg"
GIF_NAME = f"{GIF_BASENAME}.gif"

CODE_BY_BEAT = {1: "001", 2: "010", 3: "011", 4: "100"}


def fmt8(v: int) -> str:
    return f"{(v >> 4) & 0xF:04b} {v & 0xF:04b}"


def build_frames() -> list[dict]:
    """由同步时序模型生成 9 帧（装入后初态 + 每拍边沿前/上升沿后），并全部经模型断言核对。"""
    frames: list[dict] = []
    A, B, Q = 3, 0b0101, 0
    # 状态机初态：装入两个数、清空累加器刚结束，准备进入第 1 个计算状态（尚未开放写入窗口）
    frames.append(dict(
        kind="init", beat=0, A=A, B=B, Q=Q, A_next=A, B_next=B, Q_next=0,
        add_cand=Q + A, m0_used=0, wrote=False,
        pill="装入完成 · 准备第 1 拍",
        banner="已装入 3 和 0101，累加器清 0；接下来进入四个计算状态",
        fsm_now="状态机：装入/清零已完成",
        fsm_after="状态机：装入/清零已完成",
        state_code="000",
    ))

    for beat in range(1, 5):
        assert 1 <= beat <= 4
        A_pre, B_pre, Q_pre = A, B, Q
        m0 = B_pre & 1
        cand = Q_pre + A_pre  # 加法器始终用边沿前的 Q 和当前被乘数相加
        # 计算状态窗口开放，累加器写使能由 M₀ 决定
        WE = m0
        A_post = (A_pre << 1) & 0xFF
        B_post = B_pre >> 1
        Q_post = Q_pre + A_pre if WE else Q_pre

        before_pill = f"第 {beat} 拍 · 边沿前"
        before_banners = {
            1: "乘数 0101 最低位为 1，加法器已算好 0 + 3 = 3 等上升沿写入",
            2: "乘数右移成 0010，最低位为 0：加法器虽算出 3+6=9，但累加器不会写",
            3: "乘数为 0001，最低位为 1：当前被乘数已左移到 12，准备加上 3 + 12",
            4: "乘数已右移成 0000，最低位为 0：被乘数虽送到 24，累加器准备保持 15",
        }
        frames.append(dict(
            kind="before", beat=beat, A=A_pre, B=B_pre, Q=Q_pre,
            A_next=A_post, B_next=B_post, Q_next=Q_post,
            add_cand=cand, m0_used=m0, wrote=bool(WE),
            pill=before_pill, banner=before_banners[beat],
            fsm_now=f"状态机：计算状态 {beat}（{CODE_BY_BEAT[beat]}）",
            fsm_after=f"状态机：计算状态 {beat}（{CODE_BY_BEAT[beat]}）",
            state_code=CODE_BY_BEAT[beat],
        ))

        next_state_label = f"计算状态 {beat + 1}" if beat < 4 else "完成状态"
        after_banners = {
            1: "第 1 个上升沿：三只寄存器同时更新——Q 收下 3，被乘数左移到 6，乘数右移到 0010",
            2: "第 2 个上升沿：累加器没写（仍为 3），但被乘数移到 12、乘数移到 0001，移位照常",
            3: "第 3 个上升沿：3 + 12 = 15 已写入累加器；乘数右移成 0000，被乘数移到 24",
            4: "第 4 个上升沿：累加器仍保持 15（3 × 5 = 15），状态机进入完成状态",
        }
        frames.append(dict(
            kind="after", beat=beat, A=A_post, B=B_post, Q=Q_post,
            A_next=A_post, B_next=B_post, Q_next=Q_post,
            add_cand=cand, m0_used=m0, wrote=bool(WE),
            pill=(f"第 {beat} 拍 · 上升沿后" if beat < 4 else "四拍完成 · 积为 15"),
            banner=after_banners[beat],
            fsm_now=f"状态机：{next_state_label}" + (f"（{CODE_BY_BEAT[beat + 1]}）" if beat < 4 else "（101）"),
            fsm_after=f"状态机：{next_state_label}",
            state_code=(CODE_BY_BEAT[beat + 1] if beat < 4 else "101"),
            A_pre=A_pre, B_pre=B_pre, Q_pre=Q_pre,
        ))
        A, B, Q = A_post, B_post, Q_post

    return frames


FRAMES = build_frames()


def verify_model() -> None:
    # 正文表格：拍初乘数 0101/0010/0001/0000，送到加法器的被乘数 3/6/12/24，拍后累加器 3/3/15/15
    for beat, (exp_b, exp_addend, exp_q) in zip(range(1, 5), [
        (0b0101, 3, 3), (0b0010, 6, 3), (0b0001, 12, 15), (0b0000, 24, 15),
    ]):
        bframe = next(f for f in FRAMES if f["kind"] == "before" and f["beat"] == beat)
        aframe = next(f for f in FRAMES if f["kind"] == "after" and f["beat"] == beat)
        assert bframe["B"] == exp_b, (beat, bframe)
        assert bframe["A"] == exp_addend, (beat, bframe)
        assert aframe["Q"] == exp_q, (beat, aframe)
        # 相邻帧衔接：before 帧的状态变量必须等于前一张 after（或 init）帧的状态变量
        prev_frame = FRAMES[FRAMES.index(bframe) - 1]
        assert (bframe["A"], bframe["B"], bframe["Q"]) == (prev_frame["A"], prev_frame["B"], prev_frame["Q"])
        # after 帧必须等于 before 帧在上升沿算出的下一组值
        assert (aframe["A"], aframe["B"], aframe["Q"]) == (bframe["A_next"], bframe["B_next"], bframe["Q_next"])
    assert FRAMES[-1]["Q"] == 15
    # 思考题 2 事实核对（不画在正文题目前，仅自检答案与模型一致）：0010（被乘数）× 0110（乘数）
    a2, b2, q2, adds = 2, 0b0110, 0, []
    for k in range(1, 5):
        if b2 & 1:
            q2 += a2
            adds.append((k, a2))
        a2 <<= 1
        b2 >>= 1
    assert q2 == 12 and adds == [(2, 4), (3, 8)] and b2 == 0, (q2, adds, b2)
    print("Model verification passed (4 beats table, frame continuity, and Q2 arithmetic).")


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


def set_text(root: ET.Element, element_id: str, text: str, cls: str | None = None) -> None:
    el = find(root, element_id)
    el.text = text
    if cls is not None:
        el.set("class", cls)


def render_svg_file(source: Path, destination: Path, renderer: str) -> None:
    subprocess.run(
        [renderer, "--width", "1672", "--height", "941", "--keep-aspect-ratio",
         str(source), "--output", str(destination)],
        check=True,
    )


# ---------------------------------------------------------------------------
# 布局与文字自检：边界、文本重叠、重复 id、关键点宽度
# ---------------------------------------------------------------------------

MENLO_PATH = "/System/Library/Fonts/Menlo.ttc"
PINGFANG_PATH = "/System/Library/AssetsV2/com_apple_MobileAsset_Font8/86ba2c91f017a3749571a82f2c6d890ac7ffb2fb.asset/AssetData/PingFang.ttc"
_FONT_CACHE: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


def font_for(cls: str, size: int) -> ImageFont.FreeTypeFont:
    key = ("mono" if "mono" in cls else "cn", size)
    if key not in _FONT_CACHE:
        path = MENLO_PATH if key[0] == "mono" else PINGFANG_PATH
        index = 0 if key[0] == "mono" else 3  # PingFang SC Regular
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

    # 重复 id 检查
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
                # 忽略仅边缘轻触（<3px 横向或 <3px 纵向）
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

    find(root, "desc").text = s["pill"] + "。" + s["banner"] + "。"
    kind = s["kind"]
    beat = s["beat"]
    is_after = kind == "after"
    is_before = kind == "before"
    accent = GREEN if is_after else BLUE

    # 顶部说明条
    find(root, "banner-bg").set("fill", GREEN_BG_SOFT if is_after else BLUE_BG_SOFT)
    find(root, "banner-bg").set("stroke", GREEN_BORDER if is_after else BLUE_BORDER)
    find(root, "banner-pill-bg").set("fill", accent)
    set_text(root, "banner-pill", s["pill"])
    set_text(root, "banner-text", s["banner"])
    set_text(root, "fsm-state-tag", s["fsm_now"])

    # 三个寄存器当前保存的值（after 帧显示边沿后的新值，before/init 显示边沿前的值）
    A, B, Q = s["A"], s["B"], s["Q"]
    B_str = f"{B:04b}"
    set_text(root, "mcand-val", fmt8(A))
    set_text(root, "mcand-dec", f"当前值 = {A}")
    set_text(root, "acc-val", f"Q = {Q}")
    find(root, "acc-val").set("fill", GREEN if is_after else NAVY)

    # 三只寄存器在同一个上升沿一起更新：after 帧三只外框同步加粗
    find(root, "mcand-box").set("stroke-width", "3.2" if is_after else "2.2")
    find(root, "mult-box").set("stroke-width", "3.2" if is_after else "2.2")
    find(root, "acc-box").set("stroke-width", "3.4" if is_after else "2.4")
    will_write = is_before and s["wrote"]
    find(root, "acc-val-bg").set("stroke-width", "2.8" if will_write else ("2.2" if is_after else "1.5"))
    find(root, "acc-val-bg").set("stroke", BLUE if will_write else GREEN_BORDER)

    # 乘法器 4 位显示（index 3 为最低位 b0 / M₀）
    for idx in range(4):
        bit = int(B_str[idx])
        is_lsb = idx == 3
        bg = find(root, f"mcell-bg-{idx}")
        txt = find(root, f"mcell-txt-{idx}")
        if is_lsb:
            bg.set("fill", ORANGE_BG if bit == 1 else "#FFFFFF")
            bg.set("stroke", ORANGE)
            bg.set("stroke-width", "2.6")
            txt.set("fill", ORANGE_TEXT if bit == 1 else NAVY)
            txt.set("font-weight", "700")
        else:
            bg.set("fill", "#FFFFFF")
            bg.set("stroke", GREEN_BORDER)
            bg.set("stroke-width", "1.5")
            txt.set("fill", NAVY)
            txt.set("font-weight", "400" if bit == 0 else "700")
        txt.text = str(bit)

    # 加法器是组合逻辑：始终显示当前画面里 Q 与 A 的组合结果；保持旧值的是累加器，不是加法器
    live_sum = Q + A
    assert live_sum == s["add_cand"] or is_after, (s, live_sum)
    set_text(root, "adder-out", f"= {live_sum}", "mono navy")
    find(root, "adder-out").set("font-size", "26")
    find(root, "adder-out").set("fill", NAVY)

    m0 = s["m0_used"]
    if kind == "init":
        set_text(root, "adder-note", "已算稳")
        set_text(root, "acc-we-text", "清 0 就绪")
        find(root, "acc-we-text").set("fill", BLUE_TEXT)
        set_text(root, "we-wire-label", "WE = 0", "mono")
        find(root, "we-wire-label").set("fill", ORANGE_TEXT)
        we_active = False
    elif is_before:
        set_text(root, "adder-note", "等边沿采样")
        set_text(root, "acc-we-text", f"写使能 {m0}")
        find(root, "acc-we-text").set("fill", GREEN if m0 else ORANGE_TEXT)
        set_text(root, "we-wire-label", f"WE = {m0}", "mono")
        find(root, "we-wire-label").set("fill", GREEN if m0 else ORANGE_TEXT)
        we_active = bool(m0)
    else:  # after：边沿已采样完；累加器显示写入/保持结果，加法器已按新输入重算
        set_text(root, "acc-we-text", "已写入 ✓" if s["wrote"] else "保持未变")
        find(root, "acc-we-text").set("fill", GREEN if s["wrote"] else ORANGE_TEXT)
        set_text(root, "adder-note", "按新值重算")
        set_text(root, "we-wire-label", "已写入" if s["wrote"] else "未写入", "cn")
        find(root, "we-wire-label").set("fill", GREEN if s["wrote"] else ORANGE_TEXT)
        we_active = bool(s["wrote"])

    # we-wire-label 字号统一为 18，颜色与连续路径 we-wire 同步（避免框内框外两段色差截断）
    find(root, "we-wire-label").set("font-size", "18")
    we_stroke = ORANGE if we_active else "#B4C6DD"
    find(root, "we-wire").set("stroke", we_stroke)
    find(root, "we-wire").set("stroke-width", "3.4" if we_active else "2.6")
    find(root, "we-wire").set("marker-end", "url(#arrow-orange)" if we_active else "url(#arrow-grey)")
    find(root, "we-tap-dot").set("fill", we_stroke)

    # D 线上的电平始终等于加法器当前组合输出 live_sum（边沿后累加器早已锁存完毕）
    d_lbl = find(root, "d-wire-label")
    d_lbl.text = f"D = {live_sum}"
    d_lbl.set("class", "mono")
    d_lbl.set("font-size", "18")
    d_lbl.set("fill", BLUE_TEXT)
    find(root, "sum-wire").set("stroke-width", "4.4" if is_before and s["wrote"] else "3.0")

    # 左下交接逻辑卡
    if kind == "init":
        set_text(root, "logic-formula", "装入 A = 3，B = 0101，Q = 0", "cn navy")
        find(root, "logic-formula").set("font-size", "24")
        set_text(root, "logic-note1", "初值已就位：被乘数 3、乘数 0101、累加器 0")
        set_text(root, "logic-note2", "装入完成后切到内部移位反馈，进入计算状态 1")
    elif is_before:
        set_text(root, "logic-formula", f"{Q} + {A} = {s['add_cand']}", "mono navy")
        find(root, "logic-formula").set("font-size", "27")
        if s["m0_used"] == 1:
            set_text(root, "logic-note1", f"最低位 M₀ = 1：允许把候选和 {s['add_cand']} 写入累加器")
        else:
            set_text(root, "logic-note1", f"最低位 M₀ = 0：虽算出 {s['add_cand']}，累加器仍保持 {Q}")
        set_text(root, "logic-note2", f"寄存器此刻仍是旧值：被乘数 {A}、乘数 {B_str}")
    else:
        set_text(root, "logic-formula", f"边沿后累加器 Q = {s['Q']}", "cn navy")
        find(root, "logic-formula").set("font-size", "24")
        if beat == 2:
            set_text(root, "logic-note1", "第二拍关键现象：累加器没写，两个移位寄存器照样动了")
        elif s["wrote"]:
            set_text(root, "logic-note1", f"累加器已收下 {s['add_cand']}，当前部分积变为 {s['Q']}")
        else:
            set_text(root, "logic-note1", f"最低位为 0：累加器未写，继续保持 {s['Q']}")
        set_text(
            root, "logic-note2",
            f"被乘数 {s['A_pre']}→{s['A']}（左移），乘数 {s['B_pre']:04b}→{B_str}（右移）",
        )

    # 右侧表格行高亮
    for i in range(4):
        bg = find(root, f"row-bg-{i}")
        active_row = (beat - 1) if beat > 0 else -1
        if i == active_row:
            bg.set("fill", BLUE_BG)
        else:
            bg.set("fill", "#FFFFFF")

    # 三步同步机制高亮：每帧只亮一步（before 只亮①，after 只亮③，不双亮）
    active_phases = [0] if is_before else ([2] if is_after else [])
    for p in range(3):
        box = find(root, f"phase-box-{p}")
        txt = find(root, f"phase-txt-{p}")
        if p in active_phases:
            is_done_green = is_after and p == 2
            box.set("fill", GREEN_BG if is_done_green else BLUE_BG)
            box.set("stroke", GREEN_BORDER if is_done_green else BLUE)
            box.set("stroke-width", "2.6")
            txt.set("fill", GREEN if is_done_green else BLUE_TEXT)
        else:
            box.set("fill", BLUE_BG_SOFT)
            box.set("stroke", LINE_DIV)
            box.set("stroke-width", "1.6")
            txt.set("fill", NAVY)

    # 右下补充条
    if kind == "init":
        set_text(root, "bottom-note-1", "装入初值、清空累加器后才进入计算")
        set_text(root, "bottom-note-2", "四拍里只有第 1、3 拍真正写入累加器")
    elif is_before:
        set_text(root, "bottom-note-1", f"加法器用边沿前的数：{Q} + {A} = {s['add_cand']}")
        set_text(
            root, "bottom-note-2",
            f"WE = {s['m0_used']}，上升沿" + (f"写入 {s['add_cand']}" if s["m0_used"] else "只移位、不改累加器"),
        )
    else:
        set_text(root, "bottom-note-1", f"边沿后新值已就位：当前积 Q = {s['Q']}")
        if beat < 4:
            set_text(root, "bottom-note-2", f"状态机已走到{s['fsm_after'].replace('状态机：', '')}，用新值继续")
        else:
            set_text(root, "bottom-note-2", "已进入完成状态（101）：积保持 15，不再写入")

    warning_count = audit_root(root, f"GIF frame {index} ({s['pill']})")

    with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as handle:
        temp_svg = Path(handle.name)
    try:
        tree.write(temp_svg, encoding="utf-8", xml_declaration=True)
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

    preview_dir = Path("/tmp/ch24_frames")
    if preview_dir.exists():
        shutil.rmtree(preview_dir)
    preview_dir.mkdir(parents=True)

    with tempfile.TemporaryDirectory(prefix="ch24-mult-gif-") as temp_name:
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
        shutil.copyfile(CONTENT / GIF_NAME, HERE / GIF_NAME)
        print("GIF:", CONTENT / GIF_NAME, "size:", (CONTENT / GIF_NAME).stat().st_size)
        print("Preview frames in:", preview_dir)

    print("Total layout warnings:", total_warnings)


if __name__ == "__main__":
    sys.exit(main())
