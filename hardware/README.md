---
permalink: hardware/readme
---

# 黄山派硬件资源与可视化

> 目标：把黄山派的**原理图入口、电源、引脚、外设连接、数据手册、SiFli SDK / openvela 板级配置**整理到一个地方，并用一张系统图快速看懂板子。

---

## 1. 官方资料下载（最重要）

| 入口 | 链接 |
| --- | --- |
| 立创·黄山派教程 / 官方资料入口 | <https://wiki.lckfb.com/zh-hans/hspi-sf32lb52/lckfb-hspi-sf32lb52/> |
| 立创资料下载中心 | <https://wiki.lckfb.com/zh-hans/hspi-sf32lb52/download-center.html> |
| **百度网盘（官方资料包）** | <https://pan.baidu.com/s/1vZOxqFtBuWrd3VZKQWHyVw?pwd=ew73> |
| 提取码 | **`ew73`** |
| 立创开源硬件（原理图 / PCB / BOM） | <https://oshwhub.com/li-chuang-kai-fa-ban/li-chuang-huang-shan-pai-sf32lb52-kai-fa-ban-v1-2> |
| SiFli Wiki 黄山派 | <https://wiki.sifli.com/board/sf32lb52x/SF32LB52-%E9%BB%84%E5%B1%B1%E6%B4%BE.html> |
| SiFli 下载站 | <https://downloads.sifli.com/> |

> 百度网盘可能需要登录/客户端；如果链接失效，以“立创资料下载中心”和 OSHWHub 页面为准。  
> 网盘通常包含原理图、PCB、BOM、示例代码、工具等；本仓库不直接镜像大文件。

---

## 2. 本目录内容

| 文件 | 用途 |
| --- | --- |
| `index.html` | 可交互硬件资源页：总览 / 电源 / 引脚 / 外设 / 资源 |
| `overview.svg` | 系统级硬件连接图（电源、模组、显示、传感器、音频、存储、接口） |
| `pinmap.csv` | 模组 68 pin + 30p + 22p，共 120 行，机器可读 |
| `pinmap.md` | 同上的 Markdown 表格，适合 GitHub 阅读 |
| `resources.md` | 完整资源清单（本地 + 官方 + 软件 + 工具） |
| `schematic.md` | 核心板原理图 V1.2 页索引 + 关键核对结果 |
| `schematic/` | 原理图第 1–8 页渲染图（PNG，180 DPI） |
| `../assets/HSP_Block_Diagram.svg` | 官方功能框图 |
| `../scripts/render_hardware.py` | 从板卡指南解析引脚并生成上述文件 |

打开方式（WSL 没有桌面浏览器）：

```bash
# 启动本地 HTTP 服务，并尝试用 Windows 默认浏览器打开
./hardware/serve.sh

# 手动打开
# Windows 浏览器访问：http://localhost:8000/hardware/
# 也可以：
cmd.exe /c start "" "http://localhost:8000/hardware/"
```

> `xdg-open` 报 `No applications found for mimetype: text/html` 是 WSL 没有安装浏览器，
> 不是页面错误。不要为此安装桌面环境；直接用 Windows 浏览器访问上述 URL 即可。

---

## 3. 硬件速览

| 模块 | 关键信息 |
| --- | --- |
| 核心模组 | SF32LB52-MOD-1-N16R8 |
| SoC | SF32LB525UC6，HCPU Cortex-M33+ @240MHz，LCPU @24MHz |
| 存储 | 512KB + 64KB SRAM，8MB OPI-PSRAM，16MB QSPI-NOR |
| 显示 | 1.85" AMOLED，390×450，CO5300，QSPI |
| 触摸 | FT6146，I2C + INT/RST |
| 传感器 | LSM6DS3TR-C（6 轴）、MMC5603NJ（磁力计）、LTR-303ALS-01（光感） |
| 音频 | MEMS MIC、DAC、Class-D PA、GH1.25 喇叭 |
| 无线 | 双模蓝牙 6.3 |
| 存储扩展 | Micro SD，SPI1 |
| 交互 | KEY1 PA34、KEY2 PA43、RGB LED PA32、马达 PA20 |
| USB | USB 2.0 FS（PA35/PA36）、USB-C UART（CH340N，PA19/PA18） |
| 扩展 | 30p 1.27mm 排针、22p 0.5mm QSPI FPC |
| 电源 | USB-C 5V / 电池 3.7–4.7V / VSYS / VCC_3V3 |

### 3.1 原理图 V1.2 关键核对

| 项目 | V1.2 原理图实际值 |
| --- | --- |
| 充电 IC | **AW32001ECSR**（兼容 SY6105/MP2662 等；不是 SY6103） |
| OVP | **LP5305AQVF**（兼容 SY5320-DBFRS） |
| VSYS_1 开关 | LP5240HVF，使能 `PA38` |
| VCC_3V3 LDO | ETA5055，使能 `PA26` |
| 传感器 GS_3V3 | ETA5055，使能 `PA30` |
| LSM6DS3TR-C | I2C 7-bit `0x69`，INT1 `PA31` |
| MMC5603NJ | I2C 7-bit `0x30` |
| LTR-303ALS-01 | I2C 7-bit `0x29` |
| RGB LED | WS2812B-2020 |
| 音频 PA | NS4150B，`PA42` 使能 |

> 逐页说明、器件和跳线见 [schematic.md](schematic.md)；第 1–8 页 PNG 在 `schematic/`。

---

## 4. 已有本地资料

| 资料 | 路径 |
| --- | --- |
| 黄山派使用指南 | `../../source/zh_CN/board/sf32lb52x/SF32LB52-黄山派.md` |
| 英文对照 | `../../source/en/board/sf32lb52x/SF32LB52-黄山派.md` |
| 官方功能框图 | `../assets/HSP_Block_Diagram.svg` |
| 核心板正面/背面标注 | `../../source/zh_CN/board/sf32lb52x/assets/HSP_Core_T_Notes.svg` 等 |
| 屏幕板背面标注 | `../../source/zh_CN/board/sf32lb52x/assets/HSP_LCM_B_Notes.svg` |
| 跳线/测试点说明 | `../../source/zh_CN/board/sf32lb52x/assets/HSP_Core_T_Jumper.svg` |
| 芯片规格书 | `../资料/SF32LB52x-芯片技术规格书.pdf` |
| 模组规格书 | `../资料/SF32LB52-MOD-1-模组规格书.pdf` |
| 用户手册 V0.8.8 | `../资料/SF32LB52x-用户手册.pdf` |
| 用户手册 V0.8.5（下载原文件） | `../资料/UM5201-SF32LB52x-用户手册 V0p8p5.pdf` |
| 产品简介 | `../资料/SF32LB52x-产品简介.pdf` |
| 核心板原理图 V1.2 | `../资料/SCH_黄山派核心板_SCH_V1.2_2026-11-29.pdf` |
| 模组规格书 V0.2（下载原文件） | `../资料/DS5203-SF32LB52-MOD-1技术规格书+V0p2.pdf` |
| SiFli SDK 板级配置 | `/home/sf/SiFli-SDK/main/customer/boards/sf32lb52-lchspi-ulp` |
| openvela 板级配置 | `/home/sf/openvela/vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi` |
| openvela 环境笔记 | `../openvela/README.md` |
| 硬件与软件地图 | `../04-硬件与软件地图.md` |

> 本地 `source/` 和 `资料/` 属于 `SiFli-Wiki` 主仓库；如果只克隆学习计划仓库，部分路径可能不存在，请以在线官方链接为准。

---

## 5. 关键注意事项

1. **30p 电源跳线**：正常工作时 5-6（VBAT）、7-8（VSYS）、11-12（VCC_3V3）必须短接。
2. **TF 卡与 30p 复用**：PA24/25/27/28/29 同时用于 TF 卡和排针；插卡时不要把这些脚当普通 GPIO。
3. **模组 62–68 脚**：N16R8 上默认连接内部 NOR Flash，开发板不可用。
4. **22p FPC 第 14 脚**：丝印 PB05，与 PA05 是同一物理网络。
5. **充电 IC 版本**：文档中有 SY6103 / AW32001 两种记录，以实物和对应版本原理图为准。
6. **PA01**：TFT 背光 PWM / AMOLED VADD_EN，按屏幕类型和版本确认。
7. **板卡版本**：仓库文档标注 V1.0.0，立创开源硬件页面为 V1.2；接线以实物丝印为准。

---

## 6. 整理状态

- [x] 板卡指南、引脚表、30p / 22p 表
- [x] 官方功能框图、核心板/屏幕板标注、跳线说明
- [x] 芯片 / 模组 / 用户手册 / 产品简介 PDF
- [x] 系统级连接图 `overview.svg`
- [x] 可交互硬件页 `index.html`
- [x] 引脚 CSV / Markdown
- [x] SiFli SDK / openvela 板级配置索引
- [x] 官方资料下载入口（立创教程 / 下载中心 / 百度网盘）
- [x] 核心板原理图 V1.2 PDF 已归档（`资料/SCH_黄山派核心板_SCH_V1.2_2026-11-29.pdf`）
- [x] 原理图第 1–8 页已渲染为 PNG，页索引见 `schematic.md`
- [x] 模组规格书 V0.2 下载原文件已归档
- [x] 核对 V1.2 关键电源/充电/传感器差异（见 `schematic.md`）
- [ ] 完整 PCB / BOM / 屏幕板原理图本地归档
- [ ] 核对 V1.0 / V1.2 原理图差异
- [ ] 把实际板卡照片/接口照片补充到 `hardware/assets/`

---

## 7. 重新生成

```bash
cd 黄山派学习计划
python3 scripts/render_hardware.py
```

脚本会从 `source/zh_CN/board/sf32lb52x/SF32LB52-黄山派.md` 解析引脚表，生成
`overview.svg`、`pinmap.csv`、`pinmap.md`、`index.html`。