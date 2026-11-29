#!/usr/bin/env python3
"""
生成黄山派学习计划的 SVG 可视化：
- roadmap.svg       纵向学习路线图
- timeline.svg      12 周甘特图
- principles.svg    第一性原理六要素

只依赖 Python 标准库。中文字体由浏览器本地字体渲染。
"""
from __future__ import annotations

import html
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent

FONT = "'Noto Sans CJK SC','Source Han Sans SC','Microsoft YaHei','PingFang SC','WenQuanYi Micro Hei',sans-serif"
MONO = "'JetBrains Mono','Cascadia Code','SFMono-Regular',Consolas,monospace"

BG = "#0b1020"
PANEL = "#111827"
PANEL2 = "#0f172a"
LINE = "#243044"
TEXT = "#e6edf3"
MUTED = "#9aa7b8"
BLUE = "#58a6ff"
CYAN = "#39d0d8"
GREEN = "#3fb950"
ORANGE = "#f0883e"
PURPLE = "#a371f7"
PINK = "#f778ba"
YELLOW = "#e3b341"


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def defs() -> str:
    return f"""
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#080c18"/>
      <stop offset="0.55" stop-color="{BG}"/>
      <stop offset="1" stop-color="#0d1526"/>
    </linearGradient>
    <linearGradient id="spine" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{BLUE}"/>
      <stop offset="0.35" stop-color="{CYAN}"/>
      <stop offset="0.6" stop-color="{ORANGE}"/>
      <stop offset="0.82" stop-color="{PURPLE}"/>
      <stop offset="1" stop-color="{YELLOW}"/>
    </linearGradient>
    <linearGradient id="cap" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#6e40c9"/>
      <stop offset="0.55" stop-color="#1f6feb"/>
      <stop offset="1" stop-color="#39d0d8"/>
    </linearGradient>
    <linearGradient id="heroGlow" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BLUE}" stop-opacity="0.22"/>
      <stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#1e293b" stroke-width="1"/>
    </pattern>
    <filter id="shadow" x="-10%" y="-10%" width="120%" height="130%">
      <feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#000000" flood-opacity="0.35"/>
    </filter>
    <filter id="soft" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="40"/>
    </filter>
  </defs>
"""


def background(width: int, height: int) -> str:
    return f"""
  <rect width="{width}" height="{height}" fill="url(#bg)"/>
  <rect width="{width}" height="{height}" fill="url(#grid)" opacity="0.35"/>
  <circle cx="{width - 80}" cy="40" r="220" fill="url(#heroGlow)" filter="url(#soft)"/>
"""


def header(width: int, eyebrow: str, title: str, subtitle: str, badge: str) -> str:
    return f"""
  <text x="80" y="62" font-family="{FONT}" font-size="13" letter-spacing="3" fill="{CYAN}">{esc(eyebrow)}</text>
  <text x="80" y="116" font-family="{FONT}" font-size="42" font-weight="800" fill="{TEXT}">{esc(title)}</text>
  <text x="80" y="150" font-family="{FONT}" font-size="17" fill="{MUTED}">{esc(subtitle)}</text>
  <g transform="translate({width - 300}, 52)">
    <rect width="220" height="40" rx="20" fill="#0f172a" stroke="{LINE}"/>
    <circle cx="22" cy="20" r="5" fill="{GREEN}"/>
    <text x="38" y="26" font-family="{FONT}" font-size="14" fill="{TEXT}">{esc(badge)}</text>
  </g>
"""


def text(x: int, y: int, value: str, size: int = 16, fill: str = TEXT,
         weight: int = 400, family: str = FONT, anchor: str = "start",
         opacity: float = 1.0) -> str:
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
        f'opacity="{opacity}">{esc(value)}</text>'
    )


# ---------------------------------------------------------------- roadmap

STAGES = [
    dict(code="P0", week="第 1 周", title="看懂系统", color=BLUE,
         body=["板卡 / 芯片 / SDK 地图", "工具链 · hello_world · 启动日志"],
         gate="G0 能独立构建、烧录、读 1 Mbps 日志"),
    dict(code="P1", week="第 2 周", title="GPIO 与时间", color=CYAN,
         body=["WS2812 · 按键 · 中断 · RTC", "响应时间与时间基准"],
         gate="G1 按键稳定控制灯效，响应 < 50 ms"),
    dict(code="P2", week="第 3–4 周", title="总线与 RTOS", color=GREEN,
         body=["I2C 传感器 · SPI TF 卡", "线程 / IPC / 互斥量"],
         gate="G2 100 Hz 采集不掉样，TF 卡可读写"),
    dict(code="P3", week="第 5–6 周", title="显示与 LVGL", color=ORANGE,
         body=["QSPI AMOLED · 触摸 · LVGL", "表盘 · 动画 · 帧率"],
         gate="G3 390×450 表盘 ≥ 30 fps，触摸可用"),
    dict(code="P4", week="第 7–8 周", title="音频与传感器融合", color=PURPLE,
         body=["PDM 录音 · DAC 回放", "IMU 计步 · 抬腕检测"],
         gate="G4 语音备忘录 + 计步/抬腕 demo"),
    dict(code="P5", week="第 9–10 周", title="BLE 与 OTA", color=PINK,
         body=["GATT · Notify · ANCS", "DFU / OTA · 绑定"],
         gate="G5 手机收发数据，OTA 升级成功"),
    dict(code="P6", week="第 11–12 周", title="低功耗与产品化", color=YELLOW,
         body=["PM · GUI PM · 唤醒源", "电流表 · 续航模型"],
         gate="G6 给出电流表与续航估算"),
]

CAPSTONE = dict(
    code="CAP", week="毕业项目", title="HSPI Watch",
    body=["表盘 · 传感器 · 语音", "BLE 通知 · 低功耗 · OTA"],
    gate="产出：代码仓库 · 5 分钟演示 · 技术报告 · 复盘",
)


def roadmap_svg() -> str:
    width, height = 1080, 1620
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" '
           f'viewBox="0 0 {width} {height}" role="img" '
           f'aria-label="黄山派 12 周学习路线图">']
    out.append(defs())
    out.append(background(width, height))
    out.append(header(
        width,
        "SIFLI HUANGSHAN PI · LEARNING ROADMAP",
        "从第一性原理到智能手表",
        "12 周 · 7 个阶段 · 7 道门槛 · 1 个毕业项目",
        "v1.0 · 2026-11",
    ))

    # 六要素
    chips = [
        ("计算", "状态 × 指令 × 时钟", BLUE),
        ("存储", "容量 × 带宽 × 延迟", CYAN),
        ("交互", "物理量 ↔ 信号 ↔ 协议", GREEN),
        ("并发", "中断 × 调度 × 同步", ORANGE),
        ("显示", "像素 × 帧率 × 带宽", PURPLE),
        ("能量", "V × I × t", YELLOW),
    ]
    chip_y = 186
    out.append(text(80, chip_y - 10, "六个不变量", 14, MUTED, 600))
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

    # 主轴
    spine_top = 286
    spine_bottom = 1520
    out.append(
        f'<line x1="120" y1="{spine_top}" x2="120" y2="{spine_bottom}" '
        f'stroke="url(#spine)" stroke-width="4" stroke-linecap="round"/>'
    )

    card_x, card_w, card_h, step = 184, 816, 126, 158
    start_y = 262
    for i, stage in enumerate(STAGES):
        y = start_y + i * step
        color = stage["color"]
        # 节点
        out.append(
            f'<circle cx="120" cy="{y + card_h // 2}" r="24" fill="{BG}" '
            f'stroke="{color}" stroke-width="3"/>'
            f'{text(120, y + card_h // 2 + 5, stage["code"], 13, color, 800, MONO, "middle")}'
        )
        # 连接线
        out.append(
            f'<line x1="144" y1="{y + card_h // 2}" x2="{card_x}" y2="{y + card_h // 2}" '
            f'stroke="{color}" stroke-opacity="0.35" stroke-width="2"/>'
        )
        # 卡片
        out.append(
            f'<g filter="url(#shadow)"><rect x="{card_x}" y="{y}" width="{card_w}" '
            f'height="{card_h}" rx="16" fill="{PANEL}" stroke="{color}" stroke-opacity="0.45"/>'
            f'<rect x="{card_x}" y="{y}" width="6" height="{card_h}" rx="3" fill="{color}"/></g>'
        )
        out.append(text(card_x + 26, y + 28, f'{stage["code"]} · {stage["title"]}', 22, TEXT, 800))
        out.append(text(card_x + card_w - 24, y + 28, stage["week"], 14, color, 700, FONT, "end"))
        for j, line in enumerate(stage["body"]):
            out.append(text(card_x + 26, y + 56 + j * 22, line, 15, MUTED))
        # 门槛
        gate_y = y + card_h - 40
        out.append(
            f'<rect x="{card_x + 26}" y="{gate_y}" width="{card_w - 52}" height="28" '
            f'rx="14" fill="{GREEN}" fill-opacity="0.10" stroke="{GREEN}" stroke-opacity="0.35"/>'
        )
        out.append(text(card_x + 42, gate_y + 19, "◆", 11, GREEN, 700))
        out.append(text(card_x + 58, gate_y + 19, stage["gate"], 13, "#b7f0c0", 600))

    # 毕业项目卡片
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
    out.append(text(card_x + 26, cap_y + 30, "毕业项目 · HSPI Watch", 24, TEXT, 800))
    out.append(text(card_x + card_w - 24, cap_y + 30, "12 周 +", 14, PURPLE, 700, FONT, "end"))
    out.append(text(card_x + 26, cap_y + 60, CAPSTONE["body"][0], 15, MUTED))
    out.append(text(card_x + 26, cap_y + 82, CAPSTONE["body"][1], 15, MUTED))
    out.append(
        f'<rect x="{card_x + 26}" y="{cap_y + 104}" width="{card_w - 52}" height="30" '
        f'rx="15" fill="{PURPLE}" fill-opacity="0.12" stroke="{PURPLE}" stroke-opacity="0.45"/>'
    )
    out.append(text(card_x + 42, cap_y + 124, "★", 12, "#d2a8ff", 700))
    out.append(text(card_x + 58, cap_y + 124, CAPSTONE["gate"], 13, "#e2d0ff", 600))

    # 底部闭环
    footer_y = 1550
    out.append(
        f'<rect x="80" y="{footer_y}" width="920" height="44" rx="12" '
        f'fill="{PANEL2}" stroke="{LINE}"/>'
    )
    out.append(text(104, footer_y + 27, "学习闭环", 13, CYAN, 700))
    out.append(text(184, footer_y + 27, "预测  →  实验  →  测量  →  解释", 14, TEXT, 600))
    out.append(text(864, footer_y + 27, "每周至少 1 次提交 + 1 篇复盘", 12, MUTED, 400, FONT, "end"))

    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- timeline

TIMELINE_ROWS = [
    ("基础", BLUE, 0, 2, "系统/工具链"),
    ("外设与系统", CYAN, 2, 4, "总线/RTOS"),
    ("显示", ORANGE, 4, 6, "AMOLED/LVGL"),
    ("多媒体", PURPLE, 6, 8, "音频/融合"),
    ("无线", PINK, 8, 10, "BLE/OTA"),
    ("产品化", YELLOW, 10, 12, "低功耗/收尾"),
]


def timeline_svg() -> str:
    width, height = 1080, 600
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" '
           f'viewBox="0 0 {width} {height}" role="img" '
           f'aria-label="黄山派 12 周学习时间线">']
    out.append(defs())
    out.append(background(width, height))
    out.append(header(
        width,
        "12-WEEK TIMELINE · START 2026-11-30",
        "12 周学习节奏",
        "标准模式：每周 8–10 小时；可整体平移开始日期",
        "每周 8–10 h",
    ))

    chart_x, chart_y = 210, 210
    chart_w, chart_h = 790, 270
    week_w = chart_w / 12
    row_h = 36
    row_gap = 8

    # 周网格
    for i in range(13):
        x = chart_x + i * week_w
        out.append(
            f'<line x1="{x:.1f}" y1="{chart_y - 26}" x2="{x:.1f}" y2="{chart_y + chart_h}" '
            f'stroke="{LINE}" stroke-opacity="0.65" stroke-width="1"/>'
        )
    # 周标题 + 日期
    start = date(2026, 11, 30)
    for i in range(12):
        x = chart_x + (i + 0.5) * week_w
        out.append(text(round(x), chart_y - 36, f"W{i + 1}", 12, MUTED, 700, MONO, "middle"))
        d = start + timedelta(days=7 * i)
        out.append(text(round(x), chart_y - 14, d.strftime("%m/%d"), 10, "#6e7b8f", 400, MONO, "middle"))

    # 行 + 条
    for idx, (label, color, start_w, end_w, sub) in enumerate(TIMELINE_ROWS):
        y = chart_y + idx * (row_h + row_gap)
        out.append(text(chart_x - 18, y + 23, label, 13, TEXT, 600, FONT, "end"))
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
        out.append(text(round(bx + 12), y + 23, f"W{start_w + 1}–{end_w}", 11, color, 700, MONO))
        out.append(text(round(bx + 54), y + 23, sub, 11, TEXT, 500))

    # 底部图例
    legend_y = 546
    out.append(text(80, legend_y, "阶段门槛", 12, MUTED, 600))
    out.append(f'<path d="M 158 {legend_y - 5} l 6 -6 l 6 6 l -6 6 z" fill="{GREEN}"/>')
    out.append(text(176, legend_y, "G0–G6：必须通过再进入下一阶段", 12, MUTED))
    out.append(text(1000, legend_y, "建议节奏：周一读 / 周三写 / 周六实验 / 周日复盘", 12, MUTED, 400, FONT, "end"))

    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- principles

PRINCIPLES = [
    ("01", "计算", "状态 × 指令 × 时钟", "CPU 每周期做有限的事；中断打断顺序；双核是分工。", BLUE),
    ("02", "存储", "容量 × 带宽 × 延迟", "SRAM 快而小，PSRAM 大而慢，Flash 掉电保持。", CYAN),
    ("03", "交互", "物理量 ↔ 信号 ↔ 协议", "GPIO / ADC / PWM / I2C /\nSPI / QSPI / UART。", GREEN),
    ("04", "并发", "中断 × 调度 × 同步", "线程、优先级、队列、互斥量、临界区。", ORANGE),
    ("05", "显示与声音", "像素 × 帧率 / 采样 × 位深", "带宽决定画面；时钟与缓冲决定声音。", PURPLE),
    ("06", "能量与无线", "V × I × t / 射频 × 协议", "续航是占空比设计，不是单个开关。", YELLOW),
]


def principles_svg() -> str:
    width, height = 1080, 720
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" '
           f'viewBox="0 0 {width} {height}" role="img" '
           f'aria-label="第一性原理六要素">']
    out.append(defs())
    out.append(background(width, height))
    out.append(header(
        width,
        "FIRST PRINCIPLES · SIX INVARIANTS",
        "六个不变量",
        "不随芯片和 SDK 改变的事实，推导出整个学习路径",
        "从事实出发",
    ))

    card_w, card_h = 456, 150
    for i, (num, name, formula, desc, color) in enumerate(PRINCIPLES):
        col, row = i % 2, i // 2
        x = 80 + col * (card_w + 32)
        y = 190 + row * (card_h + 18)
        out.append(
            f'<g filter="url(#shadow)"><rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" '
            f'rx="16" fill="{PANEL}" stroke="{color}" stroke-opacity="0.45"/>'
            f'<rect x="{x}" y="{y}" width="6" height="{card_h}" rx="3" fill="{color}"/></g>'
        )
        out.append(text(x + 24, y + 38, num, 13, color, 800, MONO))
        out.append(text(x + 58, y + 38, name, 24, TEXT, 800))
        out.append(text(x + 24, y + 72, formula, 16, color, 600))
        # 描述最多两行，允许用 \n 指定换行
        for line_idx, line in enumerate(desc.split("\n")[:2]):
            out.append(text(x + 24, y + 104 + line_idx * 22, line, 13, MUTED))

    out.append("</svg>")
    return "\n".join(out)


def main() -> None:
    (OUT / "roadmap.svg").write_text(roadmap_svg(), encoding="utf-8")
    (OUT / "timeline.svg").write_text(timeline_svg(), encoding="utf-8")
    (OUT / "principles.svg").write_text(principles_svg(), encoding="utf-8")
    print("written:", OUT / "roadmap.svg")
    print("written:", OUT / "timeline.svg")
    print("written:", OUT / "principles.svg")


if __name__ == "__main__":
    main()
