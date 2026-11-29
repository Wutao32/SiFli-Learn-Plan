#!/usr/bin/env python3
"""
生成黄山派硬件资源可视化：
- hardware/overview.svg   系统级连接示意
- hardware/pinmap.csv     模块 / 30p / 22p 引脚表
- hardware/pinmap.md      引脚表 Markdown 版
- hardware/index.html     可交互硬件资源页

引脚数据从仓库内的黄山派指南解析，避免手工抄错。
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from render_roadmaps import (
    BLUE, CYAN, GREEN, ORANGE, PURPLE, PINK, YELLOW,
    FONT, MONO, TEXT, MUTED, PANEL, PANEL2, LINE, BG,
    background, defs, header, text,
)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "hardware"
BOARD_DOC = ROOT.parent / "source" / "zh_CN" / "board" / "sf32lb52x" / "SF32LB52-黄山派.md"

POWER = "#f0883e"
QSPI = "#e3b341"
I2C = "#39d0d8"
SPI = "#3fb950"
AUDIO = "#a371f7"
GPIO = "#58a6ff"
USB = "#f778ba"


def parse_tables() -> tuple[list[dict], list[dict], list[dict]]:
    lines = BOARD_DOC.read_text(encoding="utf-8").splitlines()
    tables: list[list[str]] = []
    cur: list[str] = []
    for line in lines:
        if line.strip().startswith("|"):
            cur.append(line.strip())
        else:
            if cur:
                tables.append(cur)
                cur = []
    if cur:
        tables.append(cur)

    parsed: list[list[dict]] = []
    for table in tables:
        rows = []
        for line in table:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and re.fullmatch(r"\d+", cells[0]):
                rows.append({
                    "pin": cells[0],
                    "signal": cells[1] if len(cells) > 1 else "",
                    "function": cells[2] if len(cells) > 2 else "",
                })
        if rows:
            parsed.append(rows)

    if len(parsed) < 3:
        raise SystemExit("未能解析出模块 / 30p / 22p 三张引脚表")

    module = parsed[0]
    header30 = parsed[1]
    fpc22 = parsed[2]
    for row in module:
        row["interface"] = "module"
    for row in header30:
        row["interface"] = "30p"
    for row in fpc22:
        row["interface"] = "22p"
    return module, header30, fpc22


def marker_defs() -> str:
    colors = {
        "power": POWER, "qspi": QSPI, "i2c": I2C,
        "spi": SPI, "audio": AUDIO, "gpio": GPIO, "usb": USB,
    }
    parts = []
    for name, color in colors.items():
        parts.append(
            f'<marker id="arrow-{name}" viewBox="0 0 10 10" refX="9" refY="5" '
            f'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker>'
        )
    return "<defs>" + "".join(parts) + "</defs>"


def card(x: int, y: int, w: int, h: int, title: str, subtitle: str, color: str) -> str:
    return (
        f'<g filter="url(#shadow)"><rect x="{x}" y="{y}" width="{w}" height="{h}" '
        f'rx="16" fill="{PANEL}" stroke="{color}" stroke-opacity="0.45"/>'
        f'<rect x="{x}" y="{y}" width="5" height="{h}" rx="2.5" fill="{color}"/></g>'
        f'{text(x + 22, y + 30, title, 20, TEXT, 800)}'
        f'{text(x + 22, y + 50, subtitle, 12, MUTED)}'
    )


def box(x: int, y: int, w: int, h: int, label: str, color: str, sub: str | None = None) -> str:
    out = (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" '
        f'fill="{PANEL2}" stroke="{color}" stroke-opacity="0.55"/>'
        f'{text(x + w // 2, y + (h // 2 + 4 if not sub else 19), label, 11, TEXT, 600, FONT, "middle")}'
    )
    if sub:
        out += text(x + w // 2, y + 36, sub, 9.5, MUTED, 400, FONT, "middle")
    return out


def arrow(x1: int, y1: int, x2: int, y2: int, color: str) -> str:
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
            f'stroke-width="1.8" marker-end="url(#arrow-{color_id(color)})"/>')


def color_id(color: str) -> str:
    return {
        POWER: "power", QSPI: "qspi", I2C: "i2c", SPI: "spi",
        AUDIO: "audio", GPIO: "gpio", USB: "usb",
    }[color]


def bus_label(x: int, y: int, label: str, color: str) -> str:
    width = max(42, int(len(label) * 7.2 + 16))
    return (
        f'<rect x="{x}" y="{y - 13}" width="{width}" height="20" rx="6" '
        f'fill="{BG}" stroke="{color}" stroke-opacity="0.5"/>'
        f'{text(x + width // 2, y + 1, label, 10, color, 700, MONO, "middle")}'
    )


def overview_svg() -> str:
    width, height = 1440, 1040
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" '
           f'viewBox="0 0 {width} {height}" role="img" '
           f'aria-label="黄山派硬件系统连接图">']
    out.append(defs())
    out.append(marker_defs())
    out.append(background(width, height))
    out.append(header(
        width,
        "HUANGSHAN PI · HARDWARE MAP",
        "黄山派硬件系统图",
        "SF32LB52-MOD-1-N16R8 · 电源 / 显示 / 传感器 / 音频 / 存储 / 扩展",
        "系统级连接示意",
    ))

    # 图例
    legend = [
        ("电源", POWER), ("QSPI", QSPI), ("I2C", I2C), ("SPI", SPI),
        ("音频", AUDIO), ("GPIO / USB", GPIO), ("连接器", USB),
    ]
    x = 80
    for label, color in legend:
        out.append(f'<circle cx="{x + 6}" cy="180" r="4" fill="{color}"/>')
        out.append(text(x + 18, 184, label, 12, TEXT, 500))
        x += 145

    # 电源
    out.append(card(40, 225, 350, 300, "电源与充电", "USB-C / 电池 / 3.3V", POWER))
    out.append(box(60, 292, 95, 34, "USB-C 5V", POWER))
    out.append(box(165, 292, 95, 34, "OVP SY5320", POWER))
    out.append(box(270, 292, 100, 34, "Charger", POWER))
    out.append(arrow(155, 309, 165, 309, POWER))
    out.append(arrow(260, 309, 270, 309, POWER))
    out.append(box(60, 342, 145, 34, "Battery 3.7–4.7V", POWER))
    out.append(box(215, 342, 155, 34, "VBAT → 模组", POWER))
    out.append(box(60, 392, 68, 34, "VSYS", POWER))
    out.append(box(136, 392, 68, 34, "LP5240", POWER))
    out.append(box(212, 392, 68, 34, "ETA5055", POWER))
    out.append(box(288, 392, 82, 34, "VCC_3V3", POWER))
    out.append(arrow(128, 409, 136, 409, POWER))
    out.append(arrow(204, 409, 212, 409, POWER))
    out.append(arrow(280, 409, 288, 409, POWER))
    out.append(text(60, 458, "充电 IC：SY6103 / AW32001（按版本）", 11, MUTED))
    out.append(text(60, 480, "电池 450–500mAh · 最大 4.5V / 500mA", 11, MUTED))
    out.append(text(60, 502, "30p 跳线：5-6 / 7-8 / 11-12", 11, MUTED))

    # 模组
    out.append(card(430, 250, 580, 300, "SF32LB52-MOD-1-N16R8", "核心模组 · SF32LB525UC6", BLUE))
    left_lines = [
        "HCPU  Cortex-M33+ @240MHz",
        "32KB I$ + 16KB D$",
        "LCPU  Cortex-M33+ @24MHz",
    ]
    right_lines = [
        "SRAM  512KB + 64KB",
        "PSRAM 8MB OPI · NOR 16MB QSPI",
        "GPU  ePicasso 2.0 Lite · BT 6.3",
    ]
    for i, line in enumerate(left_lines):
        out.append(text(454, 342 + i * 24, line, 12.5, TEXT, 500, MONO))
    for i, line in enumerate(right_lines):
        out.append(text(730, 342 + i * 24, line, 12.5, TEXT, 500, MONO))
    out.append(text(454, 430, "48MHz + 32.768kHz 晶振 · 板载 PCB 天线 · 18 × 27.9 mm", 12, MUTED))
    # 总线 pills
    bus_items = [
        ("QSPI", QSPI), ("I2C1", I2C), ("SPI1", SPI), ("I2C0", I2C),
        ("UART1", GPIO), ("USB FS", USB), ("GPIO", GPIO), ("AUD", AUDIO),
    ]
    bx = 454
    for label, color in bus_items:
        out.append(
            f'<rect x="{bx}" y="462" width="58" height="24" rx="12" '
            f'fill="{PANEL2}" stroke="{color}" stroke-opacity="0.55"/>'
            f'{text(bx + 29, 478, label, 10, color, 700, MONO, "middle")}'
        )
        bx += 64
    out.append(text(454, 518, "外设总线：QSPI / I2C / SPI / UART / USB / GPIO / 音频", 11, MUTED))

    # 显示
    out.append(card(1060, 225, 340, 300, '1.85" AMOLED', "390×450 · QSPI · 电容触摸", QSPI))
    # 屏幕小图标
    out.append(
        f'<rect x="1320" y="286" width="52" height="66" rx="8" '
        f'fill="{PANEL2}" stroke="{QSPI}" stroke-opacity="0.7"/>'
        f'<rect x="1328" y="294" width="36" height="46" rx="4" fill="{QSPI}" fill-opacity="0.18"/>'
        f'{text(1346, 366, "390×450", 9, QSPI, 600, MONO, "middle")}'
    )
    display_lines = [
        "CO5300AF-01 · BV6802W",
        "QSPI: PA03 CS / PA04 CLK",
        "PA05–08 D0–D3 · PA02 TE",
        "PA00 RST · PA01 BL/VADD_EN",
        "FT6146: PA37 SCL / PA33 SDA",
        "INT PA41 · RST PA09",
        "16 bpp · 351,000 B/frame",
    ]
    for i, line in enumerate(display_lines):
        out.append(text(1082, 324 + i * 23, line, 12, TEXT if i < 4 else MUTED))

    # 传感器
    out.append(card(40, 580, 350, 230, "传感器", "I2C1 · 3.3V", I2C))
    sensor_lines = [
        "I2C1: PA40 SCL / PA39 SDA",
        "LSM6DS3TR-C · 6 轴 IMU",
        "INT PA31",
        "MMC5603NJ · 3 轴磁力计",
        "LTR-303ALS-01 · 环境光",
    ]
    for i, line in enumerate(sensor_lines):
        out.append(text(62, 650 + i * 27, line, 13, TEXT if i in (0, 1, 3, 4) else MUTED))

    # 音频
    out.append(card(430, 620, 580, 180, "音频", "MEMS MIC · DAC · Class-D PA", AUDIO))
    out.append(box(450, 692, 80, 34, "MEMS MIC", AUDIO))
    out.append(box(545, 692, 95, 34, "MIC_ADC_IN", AUDIO))
    out.append(box(655, 692, 55, 34, "ADC", AUDIO))
    out.append(arrow(530, 709, 545, 709, AUDIO))
    out.append(arrow(640, 709, 655, 709, AUDIO))
    out.append(box(755, 692, 80, 34, "DAC1P/N", AUDIO))
    out.append(box(850, 692, 95, 34, "Class-D PA", AUDIO))
    out.append(box(960, 692, 70, 34, "Speaker", AUDIO))
    out.append(arrow(835, 709, 850, 709, AUDIO))
    out.append(arrow(945, 709, 960, 709, AUDIO))
    out.append(text(450, 752, "PA42 功放使能 · GH1.25 喇叭座", 11, MUTED))
    out.append(text(450, 774, "芯片支持 PDM / I2S；板载 MIC 走模拟 ADC", 11, MUTED))

    # 存储 / 交互 / USB
    out.append(card(1060, 580, 340, 250, "存储 / 交互 / USB", "SPI1 · GPIO · USB FS", PINK))
    storage_lines = [
        "TF 卡 SPI1",
        "PA29 CS · PA28 CLK · PA24 DO",
        "PA25 DI · PA27 CD",
        "KEY1 PA34 · KEY2 PA43",
        "RGB LED PA32 · 马达 PA20",
        "USB FS PA35 DP / PA36 DM",
        "CH340N UART PA19 TX / PA18 RX",
    ]
    for i, line in enumerate(storage_lines):
        out.append(text(1082, 642 + i * 24, line, 12, TEXT if i < 3 else MUTED))

    # 连接器
    out.append(
        f'<g filter="url(#shadow)"><rect x="40" y="860" width="1360" height="110" rx="16" '
        f'fill="{PANEL}" stroke="{LINE}"/><rect x="40" y="860" width="5" height="110" '
        f'rx="2.5" fill="{USB}"/></g>'
        f'{text(62, 890, "接口与扩展", 18, TEXT, 800)}'
        f'{text(150, 890, "正常工作时 30p 的 5-6 / 7-8 / 11-12 必须短接", 11, MUTED)}'
    )
    out.append(box(60, 905, 250, 48, "USB-C", USB, "5V · CH340N UART"))
    out.append(box(330, 905, 420, 48, "30p 排针", GPIO, "电源 + GPIO + UART + I2C + SPI + USB"))
    out.append(box(770, 905, 380, 48, "22p FPC", QSPI, "QSPI LCD + 触摸 I2C + 3.3V"))
    out.append(box(1170, 905, 210, 48, "电池", POWER, "GH1.25 · 450–500mAh"))

    # 总线连接
    out.append(f'<line x1="390" y1="360" x2="430" y2="360" stroke="{POWER}" stroke-width="2.4" marker-end="url(#arrow-power)"/>')
    out.append(bus_label(392, 350, "PWR", POWER))
    out.append(f'<line x1="1010" y1="360" x2="1060" y2="360" stroke="{QSPI}" stroke-width="2.4" marker-end="url(#arrow-qspi)"/>')
    out.append(bus_label(1014, 350, "QSPI", QSPI))
    out.append(f'<path d="M430 500 H410 V690 H390" fill="none" stroke="{I2C}" stroke-width="2.2" marker-end="url(#arrow-i2c)"/>')
    out.append(bus_label(400, 610, "I2C1", I2C))
    out.append(f'<line x1="720" y1="550" x2="720" y2="620" stroke="{AUDIO}" stroke-width="2.2" marker-end="url(#arrow-audio)"/>')
    out.append(bus_label(728, 585, "AUD", AUDIO))
    out.append(f'<path d="M1010 480 H1035 V700 H1060" fill="none" stroke="{PINK}" stroke-width="2.2" marker-end="url(#arrow-usb)"/>')
    out.append(bus_label(1014, 560, "SPI", PINK))

    out.append(text(80, 1010, "系统级连接示意，非电气原理图；完整电气连接、器件参数与 PCB 以官方原理图和设计文件为准。", 12, MUTED))
    out.append(text(80, 1030, "来源：SiFli Wiki 黄山派指南 · openvela vendor_sifli 板级 README · 立创开源硬件", 10.5, "#6e7b8f"))

    out.append("</svg>")
    return "\n".join(out)


def pinmap_csv(rows: list[dict]) -> str:
    lines = ["interface,pin,signal,function"]
    for row in rows:
        values = [row["interface"], row["pin"], row["signal"], row["function"]]
        escaped = []
        for value in values:
            value = value.replace('"', '""')
            escaped.append(f'"{value}"' if "," in value or '"' in value else value)
        lines.append(",".join(escaped))
    return "\n".join(lines) + "\n"


def pinmap_md(module: list[dict], header30: list[dict], fpc22: list[dict]) -> str:
    def table(rows: list[dict]) -> str:
        out = ["| Pin | Signal | Function |", "| --- | --- | --- |"]
        for row in rows:
            out.append(f'| {row["pin"]} | `{row["signal"]}` | {row["function"]} |')
        return "\n".join(out)

    return f"""# 黄山派引脚表

> 从 `source/zh_CN/board/sf32lb52x/SF32LB52-黄山派.md` 自动解析。  
> 完整电气连接以官方原理图/PCB 为准。

## 模组引脚（68 pin）

{table(module)}

## 30p 排针

{table(header30)}

## 22p QSPI FPC

{table(fpc22)}

## 注意

- 模组 62–68 脚在 N16R8 上默认连接内部 NOR Flash，开发板不可用。
- TF 卡使用 PA24/25/27/28/29，与 30p 排针复用；插 TF 卡时不要把这些脚当普通 GPIO。
- 22p FPC 第 14 脚丝印为 PB05，与 PA05 是同一物理网络。
- 源文档中模组第 58 脚出现两次（均为 GND），此处保留原始行。
"""


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>黄山派硬件资源与连接图</title>
<style>
:root{--bg:#080c18;--panel:#111827;--panel2:#0f172a;--line:#243044;--text:#e6edf3;--muted:#9aa7b8;--blue:#58a6ff;--cyan:#39d0d8;--green:#3fb950;--orange:#f0883e;--purple:#a371f7;--pink:#f778ba;--yellow:#e3b341;--radius:18px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font-family:"Noto Sans CJK SC","Source Han Sans SC","Microsoft YaHei","PingFang SC","WenQuanYi Micro Hei",system-ui,sans-serif;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:var(--blue);text-decoration:none}a:hover{text-decoration:underline}
code,pre{font-family:"JetBrains Mono","Cascadia Code",SFMono-Regular,Consolas,monospace}
.bg{position:fixed;inset:0;z-index:-2;background:radial-gradient(900px 500px at 85% -5%,rgba(240,136,62,.16),transparent 60%),radial-gradient(700px 420px at 5% 20%,rgba(57,208,216,.12),transparent 60%),radial-gradient(800px 500px at 50% 110%,rgba(163,113,247,.10),transparent 60%),var(--bg)}
.bg::after{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;background-image:linear-gradient(rgba(36,48,68,.35) 1px,transparent 1px),linear-gradient(90deg,rgba(36,48,68,.35) 1px,transparent 1px);background-size:48px 48px;mask-image:radial-gradient(circle at 50% 0%,#000 0%,transparent 70%)}
.wrap{max-width:1280px;margin:0 auto;padding:0 24px}
.eyebrow{font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:var(--orange);font-weight:700;margin-bottom:14px}
.hero{padding:76px 0 36px}
.hero h1{font-size:clamp(38px,5.6vw,64px);line-height:1.05;margin:0 0 18px;letter-spacing:-.03em;font-weight:800}
.hero .grad{background:linear-gradient(100deg,var(--orange),var(--yellow) 40%,var(--cyan));-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{font-size:18px;color:var(--muted);max-width:850px;margin:0 0 22px}
.badges{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:28px}
.badge{display:inline-flex;align-items:center;gap:8px;padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:rgba(17,24,39,.7);font-size:12px;color:var(--muted)}
.badge b{color:var(--text)}
.stats{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.stat{background:rgba(17,24,39,.72);border:1px solid var(--line);border-radius:14px;padding:14px 16px}
.stat b{display:block;font-size:22px;line-height:1.1;letter-spacing:-.02em}
.stat span{font-size:11px;color:var(--muted)}
.tabs{position:sticky;top:0;z-index:20;background:rgba(8,12,24,.82);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.tabs .wrap{display:flex;gap:6px;overflow-x:auto;padding-top:10px;padding-bottom:10px}
.tabs button{white-space:nowrap;padding:7px 14px;border-radius:999px;color:var(--muted);font-size:13px;font-weight:600;border:1px solid transparent;background:none;cursor:pointer;font-family:inherit}
.tabs button:hover{color:var(--text);background:var(--panel);border-color:var(--line)}
.tabs button.active{color:#0b1020;background:linear-gradient(120deg,var(--orange),var(--yellow));border-color:transparent}
section{padding:54px 0;scroll-margin-top:64px}
.tab-panel{display:none}.tab-panel.active{display:block}
.section-head{max-width:850px;margin-bottom:28px}
.section-head h2{font-size:clamp(26px,3.4vw,38px);line-height:1.15;margin:0 0 10px;letter-spacing:-.02em}
.section-head p{color:var(--muted);font-size:15px;margin:0}
.panel{background:linear-gradient(180deg,rgba(17,24,39,.94),rgba(15,23,42,.94));border:1px solid var(--line);border-radius:var(--radius);padding:18px;box-shadow:0 24px 70px rgba(0,0,0,.25)}
.panel img{display:block;width:100%;height:auto;border-radius:12px}
.panel-note{margin:12px 4px 2px;color:var(--muted);font-size:12.5px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.card{background:rgba(17,24,39,.82);border:1px solid var(--line);border-radius:16px;padding:18px 18px 16px}
.card h3{margin:0 0 6px;font-size:17px}.card p{margin:0;color:var(--muted);font-size:13px}
.card .bus{display:inline-flex;margin:0 4px 4px 0;padding:2px 8px;border-radius:999px;font-size:10px;font-weight:700;font-family:"JetBrains Mono",monospace;border:1px solid currentColor}
.card ul{margin:8px 0 0;padding-left:16px;color:var(--muted);font-size:12.5px}.card li{margin:2px 0}
.mono{font-family:"JetBrains Mono",monospace;font-size:12px}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{padding:9px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{color:var(--muted);font-size:11px;letter-spacing:.05em;text-transform:uppercase;position:sticky;top:0;background:#111827;z-index:1}
td:first-child{color:var(--cyan);font-family:"JetBrains Mono",monospace;white-space:nowrap}
.table-wrap{max-height:620px;overflow:auto;border:1px solid var(--line);border-radius:12px}
.toolbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 12px}
.toolbar button{padding:6px 12px;border-radius:999px;border:1px solid var(--line);background:var(--panel2);color:var(--muted);font-size:12px;cursor:pointer;font-family:inherit}
.toolbar button.active{color:#0b1020;background:var(--cyan);border-color:transparent}
.toolbar input{flex:1;min-width:180px;padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:var(--panel2);color:var(--text);font-family:inherit;font-size:12px;outline:none}
.toolbar input:focus{border-color:var(--cyan)}
.count{color:var(--muted);font-size:12px}
.resource{display:flex;flex-direction:column;gap:4px;background:rgba(17,24,39,.82);border:1px solid var(--line);border-radius:14px;padding:15px 16px;transition:transform .15s ease,border-color .15s ease}
.resource:hover{transform:translateY(-2px);border-color:#3b4b63;text-decoration:none}
.resource .tag{font-size:9px;letter-spacing:.12em;text-transform:uppercase;color:var(--orange);font-weight:700}
.resource strong{font-size:14px;color:var(--text)}
.resource span{font-size:12px;color:var(--muted)}
.note{margin-top:16px;padding:12px 14px;border-radius:12px;border:1px solid rgba(240,136,62,.3);background:rgba(240,136,62,.08);color:#f5c9a8;font-size:12.5px}
.kbd{font-family:"JetBrains Mono",monospace;font-size:11px;background:#0a1220;border:1px solid var(--line);border-radius:6px;padding:2px 6px;color:#c9d6e6}
footer{border-top:1px solid var(--line);padding:28px 0 38px;color:var(--muted);font-size:12.5px}
footer .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
@media (max-width:1050px){.stats{grid-template-columns:repeat(3,1fr)}.grid4{grid-template-columns:repeat(2,1fr)}.grid3{grid-template-columns:1fr 1fr}}
@media (max-width:760px){.stats{grid-template-columns:1fr 1fr}.grid2,.grid3,.grid4{grid-template-columns:1fr}.hero{padding-top:50px}section{padding:40px 0}}
@media print{.bg,.tabs{display:none!important}.tab-panel{display:block!important}body{background:#fff;color:#111}.panel,.card,.resource{background:#fff!important;border-color:#ccc!important;box-shadow:none!important}.section-head p,.card p,.card ul,.panel-note,.resource span,footer{color:#333!important}}
</style>
</head>
<body>
<div class="bg"></div>
<header class="hero">
  <div class="wrap">
    <div class="eyebrow">Huangshan Pi · Hardware Resource Map</div>
    <h1>黄山派<span class="grad">硬件系统图</span></h1>
    <p class="lead">
      把立创·黄山派的电源、模组、显示、触摸、传感器、音频、存储、按键、USB 和扩展接口
      整理成一张可读的系统连接图，并汇总官方原理图、数据手册、SDK/openvela 板级配置等已有资源。
    </p>
    <div class="badges">
      <span class="badge"><b>SF32LB52-MOD-1-N16R8</b> 核心模组</span>
      <span class="badge"><b>系统级连接</b> 非电气原理图</span>
      <span class="badge"><b>V1.x</b> 以实物/对应版本原理图为准</span>
    </div>
    <div class="stats">
      <div class="stat"><b>1.85"</b><span>AMOLED · 390×450</span></div>
      <div class="stat"><b>8 MB</b><span>OPI-PSRAM</span></div>
      <div class="stat"><b>16 MB</b><span>QSPI-NOR</span></div>
      <div class="stat"><b>BT 6.3</b><span>双模蓝牙</span></div>
      <div class="stat"><b>30p + 22p</b><span>排针 + FPC</span></div>
    </div>
  </div>
</header>

<nav class="tabs">
  <div class="wrap">
    <button class="active" data-tab="overview">总览</button>
    <button data-tab="power">电源</button>
    <button data-tab="pins">引脚</button>
    <button data-tab="peripherals">外设</button>
    <button data-tab="schematic">原理图</button>
    <button data-tab="resources">资源</button>
  </div>
</nav>

<main>
  <section id="overview" class="tab-panel active">
    <div class="wrap">
      <div class="section-head">
        <h2>一张图看懂板级连接</h2>
        <p>绿色=SPI，青色=I2C，黄色=QSPI，橙色=电源，紫色=音频，粉色=USB/存储。详细引脚见“引脚”页。</p>
      </div>
      <div class="panel">
        <img src="overview.svg" alt="黄山派系统级硬件连接图">
        <p class="panel-note">系统级连接示意，不替代官方电气原理图。完整网络、器件参数和 PCB 以官方设计文件为准。</p>
      </div>
      <div class="grid2" style="margin-top:16px">
        <div class="panel">
          <img src="../assets/HSP_Block_Diagram.svg" alt="黄山派官方功能框图">
          <p class="panel-note">官方功能框图（来自 SiFli Wiki / 本地仓库 assets）。</p>
        </div>
        <div class="card">
          <h3>核心规格</h3>
          <ul>
            <li>SoC：SF32LB525UC6，HCPU Cortex-M33+ @240MHz，LCPU @24MHz</li>
            <li>存储：512KB + 64KB SRAM，8MB OPI-PSRAM，16MB QSPI-NOR</li>
            <li>显示：1.85" AMOLED，390×450，CO5300，QSPI</li>
            <li>触摸：FT6146，I2C + INT/RST</li>
            <li>传感器：LSM6DS3TR-C、MMC5603NJ、LTR-303ALS-01</li>
            <li>音频：MEMS MIC、DAC、Class-D PA、GH1.25 喇叭</li>
            <li>无线：双模蓝牙 6.3；USB 2.0 FS</li>
            <li>扩展：30p 排针、22p QSPI FPC、TF 卡、RGB LED、马达</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section id="power" class="tab-panel">
    <div class="wrap">
      <div class="section-head">
        <h2>电源与测量点</h2>
        <p>正常工作时 30p 的 5-6、7-8、11-12 必须短接；这三组跳线也是串电流表测功耗的位置。</p>
      </div>
      <div class="grid2">
        <div class="card">
          <h3>电源树</h3>
          <p class="mono">USB-C 5V → OVP SY5320 → Charger → VSYS → LP5240 → ETA5055 → VCC_3V3</p>
          <p class="mono" style="margin-top:8px">Battery 3.7–4.7V → VBAT → 模组</p>
          <p style="margin-top:10px">充电 IC 在不同版本文档中记录为 <b>SY6103</b> 或 <b>AW32001</b>；以实物和对应版本原理图为准。</p>
        </div>
        <div class="card">
          <h3>电源轨</h3>
          <table>
            <thead><tr><th>轨</th><th>来源</th><th>用途</th></tr></thead>
            <tbody>
              <tr><td>VBUS 5V</td><td>USB-C</td><td>充电 / 系统</td></tr>
              <tr><td>VBAT 3.7–4.7V</td><td>电池 / 充电 IC</td><td>模组、马达等</td></tr>
              <tr><td>VSYS</td><td>充电 IC</td><td>系统电源</td></tr>
              <tr><td>VCC_3V3</td><td>LP5240 + ETA5055</td><td>屏幕、传感器、扩展</td></tr>
            </tbody>
          </table>
        </div>
      </div>
      <div class="grid2" style="margin-top:16px">
        <div class="card">
          <h3>30p 电源跳线</h3>
          <table>
            <thead><tr><th>排针</th><th>信号</th><th>说明</th></tr></thead>
            <tbody>
              <tr><td>5 / 6</td><td>VBAT_S / VBAT</td><td>电池与充电 IC/模组之间；正常短接</td></tr>
              <tr><td>7 / 8</td><td>VSYS_S / VSYS</td><td>系统电源；正常短接</td></tr>
              <tr><td>11 / 12</td><td>VCC_3V3_S / VCC_3V3</td><td>3.3V 主电；正常短接</td></tr>
            </tbody>
          </table>
        </div>
        <div class="card">
          <h3>电池与充电</h3>
          <ul>
            <li>450–500mAh 单芯聚合物锂电池，GH-1.25mm 正向线序</li>
            <li>最高充电电压 4.5V，最大充电电流 500mA（默认约 450mA）</li>
            <li>模组 VBAT 输入 3.7–4.7V，推荐 3.8V</li>
            <li>模组 VDD33_VOUT（17 pin）默认关闭，需要软件使能内部 LDO</li>
            <li>极性以电池座丝印为准，首次上电务必确认跳线帽</li>
          </ul>
        </div>
      </div>
      <div class="note">测量功耗时：取下对应跳线帽，把电流表串在 5-6 / 7-8 / 11-12 之间；测完恢复短接。</div>
    </div>
  </section>

  <section id="pins" class="tab-panel">
    <div class="wrap">
      <div class="section-head">
        <h2>完整引脚表</h2>
        <p>数据从 `SF32LB52-黄山派.md` 自动解析；支持按模组 / 30p / 22p 过滤和搜索。</p>
      </div>
      <div class="toolbar">
        <button class="active" data-interface="module">模组 68 pin</button>
        <button data-interface="30p">30p 排针</button>
        <button data-interface="22p">22p FPC</button>
        <input id="pin-search" type="search" placeholder="搜索信号 / 功能，例如 PA43、I2C、VBAT…">
        <span class="count" id="pin-count"></span>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Pin</th><th>Signal</th><th>Function / 说明</th></tr></thead>
          <tbody id="pin-body"></tbody>
        </table>
      </div>
      <div class="grid2" style="margin-top:16px">
        <div class="card">
          <h3>冲突与注意</h3>
          <ul>
            <li>模组 62–68 脚在 N16R8 上默认连接内部 NOR Flash，开发板不可用。</li>
            <li>TF 卡使用 PA24/25/27/28/29，与 30p 排针复用；插 TF 卡时不要把这些脚当普通 GPIO。</li>
            <li>22p FPC 第 14 脚丝印为 PB05，与 PA05 是同一物理网络。</li>
            <li>源文档中模组第 58 脚出现两次（均为 GND），表中保留原始行。</li>
          </ul>
        </div>
        <div class="card">
          <h3>下载完整数据</h3>
          <p>CSV 可直接用于脚本、表格或引脚检查：</p>
          <p style="margin-top:10px"><a href="pinmap.csv">下载 pinmap.csv</a> · <a href="pinmap.md">查看 pinmap.md</a></p>
          <p style="margin-top:10px">Markdown 版本适合在 GitHub / 编辑器里直接阅读。</p>
        </div>
      </div>
    </div>
  </section>

  <section id="peripherals" class="tab-panel">
    <div class="wrap">
      <div class="section-head">
        <h2>外设连接速查</h2>
        <p>按功能拆分；引脚以模组 Pin 表为准。软件侧对应 SiFli SDK / openvela 的板级配置。</p>
      </div>
      <div class="grid3">
        <div class="card">
          <h3>AMOLED 显示</h3>
          <span class="bus" style="color:var(--yellow)">QSPI</span><span class="bus" style="color:var(--orange)">POWER</span>
          <ul>
            <li>1.85" 390×450，CO5300AF-01</li>
            <li>PA03 CS · PA04 CLK · PA05–08 D0–D3</li>
            <li>PA02 TE · PA00 RST · PA01 BL/VADD_EN</li>
            <li>16 bpp，351,000 B/frame</li>
          </ul>
        </div>
        <div class="card">
          <h3>电容触摸</h3>
          <span class="bus" style="color:var(--cyan)">I2C</span><span class="bus" style="color:var(--blue)">GPIO</span>
          <ul>
            <li>FT6146-M00</li>
            <li>PA37 SCL · PA33 SDA</li>
            <li>PA41 INT · PA09 RST</li>
            <li>22p FPC 与屏幕一起引出</li>
          </ul>
        </div>
        <div class="card">
          <h3>传感器</h3>
          <span class="bus" style="color:var(--cyan)">I2C1</span>
          <ul>
            <li>PA40 SCL · PA39 SDA</li>
            <li>LSM6DS3TR-C 6 轴 IMU（INT PA31）</li>
            <li>MMC5603NJ 磁力计</li>
            <li>LTR-303ALS-01 环境光</li>
          </ul>
        </div>
        <div class="card">
          <h3>音频</h3>
          <span class="bus" style="color:var(--purple)">ANALOG</span><span class="bus" style="color:var(--blue)">GPIO</span>
          <ul>
            <li>MEMS MIC → MIC_ADC_IN → ADC</li>
            <li>DAC1P/N → Class-D PA（PA42 EN）</li>
            <li>GH1.25 喇叭，3W/4Ω 或 2W/8Ω</li>
            <li>芯片支持 PDM/I2S；板载 MIC 走模拟 ADC</li>
          </ul>
        </div>
        <div class="card">
          <h3>TF 卡</h3>
          <span class="bus" style="color:var(--green)">SPI1</span>
          <ul>
            <li>PA29 CS · PA28 CLK</li>
            <li>PA24 DO · PA25 DI</li>
            <li>PA27 CD</li>
            <li>与 30p 排针复用，插卡时注意冲突</li>
          </ul>
        </div>
        <div class="card">
          <h3>按键 / LED / 马达</h3>
          <span class="bus" style="color:var(--blue)">GPIO</span><span class="bus" style="color:var(--orange)">PWM</span>
          <ul>
            <li>KEY1 PA34（开关机/长按 10s 复位）</li>
            <li>KEY2 PA43（功能键）</li>
            <li>RGB LED PA32（SK6812MINI-HS）</li>
            <li>马达 PA20（PWM）</li>
          </ul>
        </div>
        <div class="card">
          <h3>USB</h3>
          <span class="bus" style="color:var(--pink)">USB</span><span class="bus" style="color:var(--blue)">UART</span>
          <ul>
            <li>USB 2.0 FS：PA35 DP / PA36 DM（30p 引出）</li>
            <li>USB-C UART：CH340N</li>
            <li>调试串口 PA19 TX / PA18 RX</li>
            <li>日志波特率 1,000,000</li>
          </ul>
        </div>
        <div class="card">
          <h3>扩展接口</h3>
          <span class="bus" style="color:var(--orange)">POWER</span><span class="bus" style="color:var(--blue)">GPIO</span>
          <ul>
            <li>30p 1.27mm 排针：电源、GPIO、UART、I2C、SPI、USB</li>
            <li>22p 0.5mm FPC：QSPI LCD + 触摸 I2C + 3.3V</li>
            <li>5-6 / 7-8 / 11-12 电源跳线</li>
            <li>支持串电流表测功耗</li>
          </ul>
        </div>
        <div class="card">
          <h3>软件对应</h3>
          <span class="bus" style="color:var(--green)">SDK</span><span class="bus" style="color:var(--cyan)">OPENVELA</span>
          <ul>
            <li>SiFli SDK 板级：`sf32lb52-lchspi-ulp`</li>
            <li>openvela 板级：`lckfb_huangshan_pi/configs/nsh`</li>
            <li>显示：`/dev/fb0`、`/dev/lcd0`</li>
            <li>触摸：`/dev/input0`；按键：`/dev/buttons`</li>
          </ul>
        </div>
      </div>
    </div>
  </section>


  <section id="schematic" class="tab-panel">
    <div class="wrap">
      <div class="section-head">
        <h2>核心板原理图 V1.2</h2>
        <p>9 页 · 更新 2025-06-26 · 点击缩略图查看原图；第 9 页为超长机械/装配图，见 PDF。</p>
      </div>
      <div class="grid2">
        <a class="resource" href="schematic/page-01.png" target="_blank" rel="noopener">
          <span class="tag">Page 01 · 核心板总图</span><strong>SF32LB52-MOD-1 引脚与功耗测试点</strong>
          <span>U1 模组 · LP5240 · USB 22Ω · 功耗测试点</span>
          <img src="schematic/page-01.png" alt="原理图第 1 页" style="width:100%;border-radius:8px;margin-top:8px">
        </a>
        <a class="resource" href="schematic/page-02.png" target="_blank" rel="noopener">
          <span class="tag">Page 02 · POWER</span><strong>OVP & Charger & 电池</strong>
          <span>LP5305AQVF · AW32001ECSR · LP5240 · ETA5055</span>
          <img src="schematic/page-02.png" alt="原理图第 2 页" style="width:100%;border-radius:8px;margin-top:8px">
        </a>
        <a class="resource" href="schematic/page-03.png" target="_blank" rel="noopener">
          <span class="tag">Page 03 · DEBUG</span><strong>USB-C / CH340N / 调试</strong>
          <span>USB1 · CH340N · CH_3V3 · PA44 VBUS_DET</span>
          <img src="schematic/page-03.png" alt="原理图第 3 页" style="width:100%;border-radius:8px;margin-top:8px">
        </a>
        <a class="resource" href="schematic/page-04.png" target="_blank" rel="noopener">
          <span class="tag">Page 04 · LCM_QSPI_Panel</span><strong>AMOLED + FT6146 触摸</strong>
          <span>22p FPC · QSPI · 触摸 I2C1 · 串阻/测试点</span>
          <img src="schematic/page-04.png" alt="原理图第 4 页" style="width:100%;border-radius:8px;margin-top:8px">
        </a>
        <a class="resource" href="schematic/page-05.png" target="_blank" rel="noopener">
          <span class="tag">Page 05 · MicroSD</span><strong>TF 卡 / SPI1</strong>
          <span>TF-115Y-ACP9 · PA29/28/24/25/27</span>
          <img src="schematic/page-05.png" alt="原理图第 5 页" style="width:100%;border-radius:8px;margin-top:8px">
        </a>
        <a class="resource" href="schematic/page-06.png" target="_blank" rel="noopener">
          <span class="tag">Page 06 · AUDIO</span><strong>Class-D PA + MEMS MIC</strong>
          <span>NS4150B · LMA2718T421-OA5 · PA42 · 喇叭 CN2</span>
          <img src="schematic/page-06.png" alt="原理图第 6 页" style="width:100%;border-radius:8px;margin-top:8px">
        </a>
        <a class="resource" href="schematic/page-07.png" target="_blank" rel="noopener">
          <span class="tag">Page 07 · GPIO / KEY / RGB</span><strong>按键 / RGB / 30p / 马达</strong>
          <span>KEY1/KEY2 · WS2812B-2020 · CN3 · 电源跳线</span>
          <img src="schematic/page-07.png" alt="原理图第 7 页" style="width:100%;border-radius:8px;margin-top:8px">
        </a>
        <a class="resource" href="schematic/page-08.png" target="_blank" rel="noopener">
          <span class="tag">Page 08 · Sensor</span><strong>IMU / 磁力计 / 环境光</strong>
          <span>LSM6DS3TR-C 0x69 · MMC5603NJ 0x30 · LTR-303ALS 0x29</span>
          <img src="schematic/page-08.png" alt="原理图第 8 页" style="width:100%;border-radius:8px;margin-top:8px">
        </a>
      </div>
      <div class="grid3" style="margin-top:16px">
        <div class="card"><h3>电源 / 充电</h3><p>OVP <b>LP5305AQVF</b>（兼容 SY5320）；Charger <b>AW32001ECSR</b>（兼容 SY6105 / MP2662 等）。V1.2 实际不是 SY6103。</p></div>
        <div class="card"><h3>传感器 I2C</h3><p>LSM6DS3TR-C <b>0x69</b> · MMC5603NJ <b>0x30</b> · LTR-303ALS-01 <b>0x29</b>；GS_3V3 由 <b>PA30</b> 控制。</p></div>
        <div class="card"><h3>版本差异</h3><p>RGB 为 <b>WS2812B-2020</b>（文档写 SK6812）；模组 V0.2 写 BT 5.3，当前资料写 BT 6.3。</p></div>
      </div>
      <div class="note">第 9 页为超长机械/装配图；完整 PDF：<a href="../资料/SCH_黄山派核心板_SCH_V1.2_2026-11-29.pdf">SCH_黄山派核心板_SCH_V1.2_2026-11-29.pdf</a> · 页索引：<a href="schematic.md">schematic.md</a></div>
    </div>
  </section>

  <section id="resources" class="tab-panel">
    <div class="wrap">
      <div class="section-head">
        <h2>已有资源清单</h2>
        <p>本地资料 + 官方链接，按“文档 / 设计 / 软件 / 数据手册”分类。路径相对于 `黄山派学习计划/`。</p>
      </div>
      <div class="note" style="margin:0 0 16px">
        官方硬件资料入口：<a href="https://wiki.lckfb.com/zh-hans/hspi-sf32lb52/lckfb-hspi-sf32lb52/" target="_blank" rel="noopener">立创黄山派教程</a>
        · <a href="https://wiki.lckfb.com/zh-hans/hspi-sf32lb52/download-center.html" target="_blank" rel="noopener">资料下载中心</a>
        · <a href="https://pan.baidu.com/s/1vZOxqFtBuWrd3VZKQWHyVw?pwd=ew73" target="_blank" rel="noopener">百度网盘（提取码 ew73）</a>
      </div>
      <div class="note" style="margin:0 0 16px;border-color:rgba(63,185,80,.3);background:rgba(63,185,80,.08);color:#b7f0c0">
        ✅ 已归档本地文件：核心板原理图 V1.2（2026-11-29） · 模组规格书 V0.2。PDF 内容未由 AI 直接解析，按文件名/版本/大小登记。
      </div>
      <div class="grid3">
        <a class="resource" href="https://wiki.sifli.com/board/sf32lb52x/SF32LB52-%E9%BB%84%E5%B1%B1%E6%B4%BE.html" target="_blank" rel="noopener"><span class="tag">Official · Board</span><strong>黄山派使用指南</strong><span>官方 Wiki · 本地 source/zh_CN/board/sf32lb52x</span></a>
        <a class="resource" href="../assets/HSP_Block_Diagram.svg"><span class="tag">Local · Diagram</span><strong>官方功能框图</strong><span>HSP_Block_Diagram.svg</span></a>
        <a class="resource" href="https://wiki.sifli.com/board/sf32lb52x/SF32LB52-%E9%BB%84%E5%B1%B1%E6%B4%BE.html" target="_blank" rel="noopener"><span class="tag">Official · Wiki</span><strong>SiFli Wiki 黄山派</strong><span>官方板卡指南、引脚、电源、屏幕</span></a>
        <a class="resource" href="https://wiki.lckfb.com/zh-hans/hspi-sf32lb52/lckfb-hspi-sf32lb52/" target="_blank" rel="noopener"><span class="tag">Official · LCSC</span><strong>立创黄山派教程 / 资料入口</strong><span>环境、GPIO、I2C、LVGL、watch UI</span></a>
        <a class="resource" href="https://wiki.lckfb.com/zh-hans/hspi-sf32lb52/hardware/board.html" target="_blank" rel="noopener"><span class="tag">Official · Hardware</span><strong>立创硬件文档</strong><span>引脚、原理图、板级说明</span></a>
        <a class="resource" href="https://wiki.lckfb.com/zh-hans/hspi-sf32lb52/download-center.html" target="_blank" rel="noopener"><span class="tag">Official · Download</span><strong>立创资料下载中心</strong><span>原理图、PCB、示例、工具</span></a>
        <a class="resource" href="https://pan.baidu.com/s/1vZOxqFtBuWrd3VZKQWHyVw?pwd=ew73" target="_blank" rel="noopener"><span class="tag">Official · Download</span><strong>立创官方资料网盘</strong><span>提取码 ew73 · 原理图/PCB/BOM/示例</span></a>
        <a class="resource" href="https://oshwhub.com/li-chuang-kai-fa-ban/li-chuang-huang-shan-pai-sf32lb52-kai-fa-ban-v1-2" target="_blank" rel="noopener"><span class="tag">Design · OSHWHub</span><strong>黄山派开源硬件</strong><span>原理图 / PCB / BOM（V1.2）</span></a>
        <a class="resource" href="../资料/SF32LB52x-芯片技术规格书.pdf"><span class="tag">Local · PDF</span><strong>SF32LB52x 芯片规格书</strong><span>DS5201 V2.5.3</span></a>
        <a class="resource" href="../资料/SF32LB52-MOD-1-模组规格书.pdf"><span class="tag">Local · PDF</span><strong>SF32LB52-MOD-1 模组规格书</strong><span>DS5203 V0.3</span></a>
        <a class="resource" href="../资料/SF32LB52x-用户手册.pdf"><span class="tag">Local · PDF</span><strong>SF32LB52x 用户手册</strong><span>UM5201 V0.8.8</span></a>
        <a class="resource" href="../资料/UM5201-SF32LB52x-用户手册 V0p8p5.pdf"><span class="tag">Local · PDF</span><strong>用户手册 V0.8.5</strong><span>下载原文件 · 已有 V0.8.8</span></a>
        <a class="resource" href="../资料/SF32LB52x-产品简介.pdf"><span class="tag">Local · PDF</span><strong>SF32LB52x 产品简介</strong><span>PB5201</span></a>
        <a class="resource" href="../资料/SCH_黄山派核心板_SCH_V1.2_2026-11-29.pdf"><span class="tag">Local · Schematic</span><strong>核心板原理图 V1.2</strong><span>2026-11-29 · 4.7 MB</span></a>
        <a class="resource" href="schematic.md"><span class="tag">Local · Schematic</span><strong>原理图页索引</strong><span>9 页 · 关键器件/地址/跳线</span></a>
        <a class="resource" href="../资料/DS5203-SF32LB52-MOD-1技术规格书+V0p2.pdf"><span class="tag">Local · PDF</span><strong>模组规格书 V0.2</strong><span>下载原文件 · 已有 V0.3</span></a>
        <a class="resource" href="../openvela/README.md"><span class="tag">Local · OpenVela</span><strong>openvela 工作区笔记</strong><span>板级路径、构建、烧录、NSH</span></a>
        <a class="resource" href="https://github.com/open-vela/vendor_sifli/blob/dev-ai-contest-2026/boards/sf32lb52/lckfb_huangshan_pi/README_zh-cn.md" target="_blank" rel="noopener"><span class="tag">Software · OpenVela</span><strong>openvela 黄山派板级 README</strong><span>构建 / 烧录 / 外设 / NSH</span></a>
        <a class="resource" href="https://github.com/OpenSiFli/SiFli-SDK/tree/main/customer/boards/sf32lb52-lchspi-ulp" target="_blank" rel="noopener"><span class="tag">Software · SDK</span><strong>SiFli SDK 板级配置</strong><span>board.conf、引脚、显示/触摸/音频</span></a>
        <a class="resource" href="../04-硬件与软件地图.md"><span class="tag">Local · Notes</span><strong>硬件与软件地图</strong><span>电源、信号链、启动链、构建/烧录</span></a>
      </div>
      <div class="note">
        版本提示：仓库板卡文档标注 V1.0.0，立创开源硬件页面为 V1.2；充电 IC 在不同文档中记录为 SY6103 / AW32001。
        接线和器件以实物丝印、对应版本原理图/PCB 为准。
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <div>黄山派硬件资源整理 · 2026-11 · 系统级连接示意，非电气原理图</div>
    <div>数据来源：SiFli Wiki · 立创开发板 · openvela vendor_sifli · 本地仓库</div>
  </div>
</footer>

<script>
const PIN_DATA = __PIN_DATA__;
const state = { interface: "module", q: "" };
const body = document.getElementById("pin-body");
const count = document.getElementById("pin-count");
const search = document.getElementById("pin-search");

function renderPins() {
  const q = state.q.replace(/_/g, "");
  const rows = PIN_DATA.filter(r => {
    if (r.interface !== state.interface) return false;
    if (!q) return true;
    const hay = (r.pin + " " + r.signal + " " + r.function).toLowerCase().replace(/_/g, "");
    return hay.includes(q);
  });
  body.innerHTML = rows.map(r =>
    `<tr><td>${r.pin}</td><td><code>${r.signal}</code></td><td>${r.function}</td></tr>`
  ).join("");
  count.textContent = `${rows.length} 项`;
}
document.querySelectorAll("[data-interface]").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("[data-interface]").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    state.interface = btn.dataset.interface;
    renderPins();
  });
});
search.addEventListener("input", e => { state.q = e.target.value.trim().toLowerCase(); renderPins(); });
renderPins();

document.querySelectorAll("[data-tab]").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("[data-tab]").forEach(b => b.classList.remove("active"));
    document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById(btn.dataset.tab).classList.add("active");
    window.scrollTo({ top: 0, behavior: "smooth" });
  });
});
</script>
</body>
</html>
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    module, header30, fpc22 = parse_tables()
    all_rows = module + header30 + fpc22

    (OUT / "pinmap.csv").write_text(pinmap_csv(all_rows), encoding="utf-8")
    (OUT / "pinmap.md").write_text(pinmap_md(module, header30, fpc22), encoding="utf-8")
    (OUT / "overview.svg").write_text(overview_svg(), encoding="utf-8")

    data = [
        {"interface": r["interface"], "pin": r["pin"], "signal": r["signal"], "function": r["function"]}
        for r in all_rows
    ]
    html = HTML_TEMPLATE.replace("__PIN_DATA__", json.dumps(data, ensure_ascii=False))
    (OUT / "index.html").write_text(html, encoding="utf-8")

    print("written:", OUT / "overview.svg")
    print("written:", OUT / "pinmap.csv")
    print("written:", OUT / "pinmap.md")
    print("written:", OUT / "index.html")
    print("pins:", len(all_rows), "(module", len(module), "/ 30p", len(header30), "/ 22p", len(fpc22), ")")


if __name__ == "__main__":
    main()
