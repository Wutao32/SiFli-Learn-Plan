#!/usr/bin/env python3
"""
生成 openvela 学习路线 SVG：
- openvela-roadmap.svg
- openvela-timeline.svg

复用 render_roadmaps.py 的绘图工具与配色。
"""
from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path

from render_roadmaps import (
    BLUE, CYAN, GREEN, ORANGE, PURPLE, PINK, YELLOW,
    FONT, MONO, TEXT, MUTED, PANEL, PANEL2, LINE, BG,
    background, defs, header, text,
)

OUT = Path(__file__).resolve().parent.parent

STAGES = [
    dict(code="O0", week="第 1 周", title="迁移认知与环境", color=BLUE,
         body=["openvela / NuttX 架构 · repo/manifest", "构建 · 烧录 · 进入 NSH"],
         gate="G-O0  nsh> · uname -a · free 看到 8 MB PSRAM"),
    dict(code="O1", week="第 2 周", title="板级外设与 VFS", color=CYAN,
         body=["/dev/* · fb · buttons · i2c · adc", "用 NSH 逐项验证硬件"],
         gate="G-O1  所有 /dev 节点可用，外设自检通过"),
    dict(code="O2", week="第 3–4 周", title="NuttX 应用与并发", color=GREEN,
         body=["task / pthread · sem / queue", "VFS · NSH builtin · CMake app"],
         gate="G-O2  应用从 NSH 启动，2 小时稳定"),
    dict(code="O3", week="第 5–6 周", title="显示、触摸与 LVGL", color=ORANGE,
         body=["CO5300 · FT6146 · framebuffer", "390×450 表盘 · 触摸交互"],
         gate="G-O3  表盘 ≥ 30 fps，触摸可用"),
    dict(code="O4", week="第 7 周", title="传感器、电源与多媒体", color=PURPLE,
         body=["IMU / 磁力 / 光感 · 电池", "音频支持待确认（feature 分支）"],
         gate="G-O4  传感器数据 + 功耗表；音频可选"),
    dict(code="O5", week="第 8 周", title="连接、应用框架与 AI", color=PINK,
         body=["BLE / quickapp / AI（按支持度选做）", "输出支持矩阵与决策"],
         gate="G-O5  一个 demo，或明确的支持缺口"),
    dict(code="O6", week="第 9–10 周", title="产品化与毕业项目", color=YELLOW,
         body=["OpenVela Watch · 性能 / 功耗 / 稳定", "可复现构建 · 演示 · 复盘"],
         gate="G-O6  5 分钟演示 + 30 分钟稳定 + 可复现"),
]

CAPSTONE = dict(
    code="CAP", week="10 周 +", title="OpenVela Watch",
    body=["表盘 · 传感器 · 电源", "连接 / 音频 / AI（按支持度选做）"],
    gate="产出：代码仓库 · 支持矩阵 · 5 分钟演示 · 技术报告 · 复盘",
)


def roadmap_svg() -> str:
    width, height = 1080, 1620
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" '
           f'viewBox="0 0 {width} {height}" role="img" '
           f'aria-label="黄山派 openvela 学习路线图">']
    out.append(defs())
    out.append(background(width, height))
    out.append(header(
        width,
        "OPENVELA · NUTTX · HUANGSHAN PI",
        "从 RT-Thread 到 openvela",
        "10 周 · 7 个阶段 · 7 道门槛 · 1 个 OpenVela Watch",
        "dev-ai-contest-2026",
    ))

    chips = [
        ("NuttX", "任务 × VFS × POSIX", BLUE),
        ("repo", "manifest × 多仓库", CYAN),
        ("CMake", "Kconfig × Ninja", GREEN),
        ("NSH", "nsh> 命令与自检", ORANGE),
        ("BSP", "co5300 × ft6146", PURPLE),
        ("边界", "音频/BLE/PM 待验证", YELLOW),
    ]
    chip_y = 186
    out.append(text(80, chip_y - 10, "迁移的六个关键词", 14, MUTED, 600))
    chip_w = 152
    for i, (name, formula, color) in enumerate(chips):
        x = 80 + i * (chip_w + 12)
        out.append(
            f'<g><rect x="{x}" y="{chip_y}" width="{chip_w}" height="52" rx="12" '
            f'fill="{PANEL2}" stroke="{color}" stroke-opacity="0.55"/>'
            f'<circle cx="{x + 18}" cy="{chip_y + 18}" r="4" fill="{color}"/>'
            f'{text(x + 30, chip_y + 23, name, 15, TEXT, 700)}'
            f'{text(x + 14, chip_y + 42, formula, 11, MUTED)}</g>'
        )

    spine_top, spine_bottom = 286, 1520
    out.append(
        f'<line x1="120" y1="{spine_top}" x2="120" y2="{spine_bottom}" '
        f'stroke="url(#spine)" stroke-width="4" stroke-linecap="round"/>'
    )

    card_x, card_w, card_h, step = 184, 816, 126, 158
    start_y = 262
    for i, stage in enumerate(STAGES):
        y = start_y + i * step
        color = stage["color"]
        out.append(
            f'<circle cx="120" cy="{y + card_h // 2}" r="24" fill="{BG}" '
            f'stroke="{color}" stroke-width="3"/>'
            f'{text(120, y + card_h // 2 + 5, stage["code"], 13, color, 800, MONO, "middle")}'
        )
        out.append(
            f'<line x1="144" y1="{y + card_h // 2}" x2="{card_x}" y2="{y + card_h // 2}" '
            f'stroke="{color}" stroke-opacity="0.35" stroke-width="2"/>'
        )
        out.append(
            f'<g filter="url(#shadow)"><rect x="{card_x}" y="{y}" width="{card_w}" '
            f'height="{card_h}" rx="16" fill="{PANEL}" stroke="{color}" stroke-opacity="0.45"/>'
            f'<rect x="{card_x}" y="{y}" width="6" height="{card_h}" rx="3" fill="{color}"/></g>'
        )
        out.append(text(card_x + 26, y + 28, f'{stage["code"]} · {stage["title"]}', 22, TEXT, 800))
        out.append(text(card_x + card_w - 24, y + 28, stage["week"], 14, color, 700, FONT, "end"))
        for j, line in enumerate(stage["body"]):
            out.append(text(card_x + 26, y + 56 + j * 22, line, 15, MUTED))
        gate_y = y + card_h - 40
        out.append(
            f'<rect x="{card_x + 26}" y="{gate_y}" width="{card_w - 52}" height="28" '
            f'rx="14" fill="{GREEN}" fill-opacity="0.10" stroke="{GREEN}" stroke-opacity="0.35"/>'
        )
        out.append(text(card_x + 42, gate_y + 19, "◆", 11, GREEN, 700))
        out.append(text(card_x + 58, gate_y + 19, stage["gate"], 13, "#b7f0c0", 600))

    cap_y = start_y + len(STAGES) * step
    out.append(
        f'<circle cx="120" cy="{cap_y + 70}" r="28" fill="{BG}" stroke="url(#cap)" stroke-width="3"/>'
        f'{text(120, cap_y + 75, "CAP", 13, "#d2a8ff", 800, MONO, "middle")}'
    )
    out.append(
        f'<line x1="148" y1="{cap_y + 70}" x2="{card_x}" y2="{cap_y + 70}" '
        f'stroke="{PURPLE}" stroke-opacity="0.5" stroke-width="2"/>'
    )
    out.append(
        f'<g filter="url(#shadow)"><rect x="{card_x}" y="{cap_y}" width="{card_w}" height="154" '
        f'rx="18" fill="{PANEL}" stroke="url(#cap)" stroke-width="2"/>'
        f'<rect x="{card_x}" y="{cap_y}" width="6" height="154" rx="3" fill="url(#cap)"/></g>'
    )
    out.append(text(card_x + 26, cap_y + 30, "毕业项目 · OpenVela Watch", 24, TEXT, 800))
    out.append(text(card_x + card_w - 24, cap_y + 30, "10 周 +", 14, PURPLE, 700, FONT, "end"))
    out.append(text(card_x + 26, cap_y + 60, CAPSTONE["body"][0], 15, MUTED))
    out.append(text(card_x + 26, cap_y + 82, CAPSTONE["body"][1], 15, MUTED))
    out.append(
        f'<rect x="{card_x + 26}" y="{cap_y + 104}" width="{card_w - 52}" height="30" '
        f'rx="15" fill="{PURPLE}" fill-opacity="0.12" stroke="{PURPLE}" stroke-opacity="0.45"/>'
    )
    out.append(text(card_x + 42, cap_y + 124, "★", 12, "#d2a8ff", 700))
    out.append(text(card_x + 58, cap_y + 124, CAPSTONE["gate"], 13, "#e2d0ff", 600))

    footer_y = 1550
    out.append(
        f'<rect x="80" y="{footer_y}" width="920" height="44" rx="12" '
        f'fill="{PANEL2}" stroke="{LINE}"/>'
    )
    out.append(text(104, footer_y + 27, "学习闭环", 13, CYAN, 700))
    out.append(text(184, footer_y + 27, "构建  →  启动  →  验证  →  复盘", 14, TEXT, 600))
    out.append(text(968, footer_y + 27, "锁分支：dev-ai-contest-2026", 12, MUTED, 400, FONT, "end"))

    out.append("</svg>")
    return "\n".join(out)


TIMELINE_ROWS = [
    ("迁移", BLUE, 0, 1, "环境 / NSH"),
    ("板级", CYAN, 1, 2, "/dev / VFS"),
    ("应用", GREEN, 2, 4, "NuttX App"),
    ("显示", ORANGE, 4, 6, "LVGL 表盘"),
    ("外设", PURPLE, 6, 7, "传感器/电源"),
    ("连接", PINK, 7, 8, "BLE/框架"),
    ("产品化", YELLOW, 8, 10, "OpenVela Watch"),
]


def timeline_svg() -> str:
    width, height = 1080, 600
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" '
           f'viewBox="0 0 {width} {height}" role="img" '
           f'aria-label="黄山派 openvela 10 周时间线">']
    out.append(defs())
    out.append(background(width, height))
    out.append(header(
        width,
        "OPENVELA TIMELINE · START 2026-11-30",
        "10 周学习节奏",
        "标准模式：每周 8–10 小时；从现有 P0 之后切入",
        "每周 8–10 h",
    ))

    chart_x, chart_y = 210, 200
    chart_w, chart_h = 790, 270
    week_w = chart_w / 10
    row_h, row_gap = 32, 5

    for i in range(11):
        x = chart_x + i * week_w
        out.append(
            f'<line x1="{x:.1f}" y1="{chart_y - 24}" x2="{x:.1f}" y2="{chart_y + chart_h}" '
            f'stroke="{LINE}" stroke-opacity="0.65" stroke-width="1"/>'
        )

    start = date(2026, 11, 30)
    for i in range(10):
        x = chart_x + (i + 0.5) * week_w
        out.append(text(round(x), chart_y - 34, f"W{i + 1}", 12, MUTED, 700, MONO, "middle"))
        d = start + timedelta(days=7 * i)
        out.append(text(round(x), chart_y - 13, d.strftime("%m/%d"), 10, "#6e7b8f", 400, MONO, "middle"))

    for idx, (label, color, start_w, end_w, sub) in enumerate(TIMELINE_ROWS):
        y = chart_y + idx * (row_h + row_gap)
        out.append(text(chart_x - 18, y + 21, label, 13, TEXT, 600, FONT, "end"))
        out.append(
            f'<rect x="{chart_x}" y="{y}" width="{chart_w}" height="{row_h}" rx="8" '
            f'fill="{PANEL2}" stroke="{LINE}" stroke-opacity="0.6"/>'
        )
        bx = chart_x + start_w * week_w
        bw = (end_w - start_w) * week_w
        out.append(
            f'<rect x="{bx + 3:.1f}" y="{y + 3}" width="{bw - 6:.1f}" height="{row_h - 6}" '
            f'rx="6" fill="{color}" fill-opacity="0.20" stroke="{color}" stroke-opacity="0.8"/>'
        )
        out.append(text(round(bx + 10), y + 21, f"W{start_w + 1}–{end_w}" if end_w > start_w + 1 else f"W{start_w + 1}",
                        10.5, color, 700, MONO))
        out.append(text(round(bx + 50), y + 21, sub, 11, TEXT, 500))

    legend_y = 546
    out.append(text(80, legend_y, "分支约束", 12, MUTED, 600))
    out.append(text(156, legend_y, "仅 dev-ai-contest-2026 可编译；trunk / dev 尚未合入芯片层依赖", 12, MUTED))
    out.append(text(1000, legend_y, "音频 / BLE / PM：先验证，再承诺", 12, MUTED, 400, FONT, "end"))

    out.append("</svg>")
    return "\n".join(out)


def main() -> None:
    (OUT / "openvela-roadmap.svg").write_text(roadmap_svg(), encoding="utf-8")
    (OUT / "openvela-timeline.svg").write_text(timeline_svg(), encoding="utf-8")
    print("written:", OUT / "openvela-roadmap.svg")
    print("written:", OUT / "openvela-timeline.svg")


if __name__ == "__main__":
    main()
