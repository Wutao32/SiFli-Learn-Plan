---
permalink: hardware/resources
---

# 黄山派资源清单

> 整理原则：**官方原文件优先、本地可离线优先、链接可追溯**。  
> 大文件（原理图/PCB/BOM/示例包）以官方网盘和 OSHWHub 为主，本仓库只保存索引和必要的小文件。

---

## 1. 官方下载入口

| 资源 | 链接 | 说明 |
| --- | --- | --- |
| 立创·黄山派教程 / 官方资料入口 | <https://wiki.lckfb.com/zh-hans/hspi-sf32lb52/lckfb-hspi-sf32lb52/> | 环境、GPIO、I2C、LVGL、watch UI、小智 AI |
| 立创资料下载中心 | <https://wiki.lckfb.com/zh-hans/hspi-sf32lb52/download-center.html> | 官方资料包入口 |
| **百度网盘（官方资料包）** | <https://pan.baidu.com/s/1vZOxqFtBuWrd3VZKQWHyVw?pwd=ew73> | **提取码：`ew73`** |
| 立创开源硬件（V1.2） | <https://oshwhub.com/li-chuang-kai-fa-ban/li-chuang-huang-shan-pai-sf32lb52-kai-fa-ban-v1-2> | 原理图 / PCB / BOM |
| SiFli Wiki 黄山派 | <https://wiki.sifli.com/board/sf32lb52x/SF32LB52-%E9%BB%84%E5%B1%B1%E6%B4%BE.html> | 官方板卡指南 |
| SiFli 下载站 | <https://downloads.sifli.com/> | 芯片/模组/开发板设计文件 |
| 黄山派设计图纸（.epro） | <https://downloads.sifli.com/hardware/files/documentation/ProPrj_立创·黄山派SF32LB52开发板V1.2(202504250924).epro?> | 需要立创 EDA 打开 |

> 百度网盘可能需要登录或客户端；若无法访问，优先使用“资料下载中心”和 OSHWHub。

---

## 2. 板卡文档与设计

| 资源 | 本地路径 / 链接 | 状态 |
| --- | --- | --- |
| 黄山派使用指南（中文） | `../../source/zh_CN/board/sf32lb52x/SF32LB52-黄山派.md` | 本地 |
| 黄山派使用指南（英文） | `../../source/en/board/sf32lb52x/SF32LB52-黄山派.md` | 本地 |
| 官方功能框图 | `../assets/HSP_Block_Diagram.svg` | 本地 |
| 核心板正面标注 | `../../source/zh_CN/board/sf32lb52x/assets/HSP_Core_T_Notes.svg` | 本地 |
| 核心板背面标注 | `../../source/zh_CN/board/sf32lb52x/assets/HSP_Core_B_Notes.svg` | 本地 |
| 屏幕板背面标注 | `../../source/zh_CN/board/sf32lb52x/assets/HSP_LCM_B_Notes.svg` | 本地 |
| 跳线/测试点说明 | `../../source/zh_CN/board/sf32lb52x/assets/HSP_Core_T_Jumper.svg` | 本地 |
| 立创硬件文档 | <https://wiki.lckfb.com/zh-hans/hspi-sf32lb52/hardware/board.html> | 在线 |
| 原理图 / PCB / BOM | <https://oshwhub.com/li-chuang-kai-fa-ban/li-chuang-huang-shan-pai-sf32lb52-kai-fa-ban-v1-2> | 在线 |
| 官方资料包 | 百度网盘，提取码 `ew73` | 在线 |
| **黄山派核心板原理图 V1.2** | `../资料/SCH_黄山派核心板_SCH_V1.2_2026-11-29.pdf` | 本地 ✅ |
| 原理图/PCB 检查清单 | <https://downloads.sifli.com/hardware/files/documentation/SF32LB52%20Schematic%26PCB%20checklist_V1.0_20260121.xlsx> | 在线 |

### 版本提示（按 V1.2 原理图核对）

- 仓库板卡文档标注 **V1.0.0**；立创开源硬件页面和本次下载的原理图为 **V1.2**。接线以实物丝印和对应版本原理图为准。
- **充电 IC**：V1.2 原理图实际为 **AW32001ECSR**（兼容 MP2662 / ETA4662 / SGM41562 / AW32001E / SY6105）；板卡指南里的 **SY6103** 与 V1.2 不一致。
- **OVP**：V1.2 为 **LP5305AQVF**，标注兼容 **SY5320-DBFRS**。
- **RGB LED**：V1.2 为 **WS2812B-2020**；板卡指南写 SK6812MINI-HS。两者都是单线 RGB LED，时序/协议需按实际器件确认。
- **按键**：KEY1=PA34（开关机/长按复位），KEY2=PA43（功能键）；V1.2 原理图里两者都把 **VBAT** 接到 GPIO。立创硬件文档提示“未接入电池的情况下可能长按不可用”。
- **蓝牙版本**：模组规格书 V0.2 写双模蓝牙 **5.3**；当前 52x 选型表/板卡资料写 **6.3**，属于文档版本差异。
- PA01 在不同配置中可能是 **TFT 背光 PWM** 或 **AMOLED VADD_EN**。
- 22p FPC 第 14 脚丝印为 **PB05**，与 **PA05** 是同一物理网络。

> 原理图页索引与逐页核对：`schematic.md`（第 1–8 页 PNG 在 `schematic/`）。

---

## 3. 数据手册

### 本地 PDF

| 文档 | 路径 |
| --- | --- |
| SF32LB52x 产品简介（PB5201） | `../资料/SF32LB52x-产品简介.pdf` |
| SF32LB52x 芯片技术规格书（DS5201 V2.5.3） | `../资料/SF32LB52x-芯片技术规格书.pdf` |
| SF32LB52-MOD-1 模组规格书（DS5203 V0.3） | `../资料/SF32LB52-MOD-1-模组规格书.pdf` |
| SF32LB52-MOD-1 模组规格书（DS5203 V0.2，下载原文件） | `../资料/DS5203-SF32LB52-MOD-1技术规格书+V0p2.pdf` |
| SF32LB52x 用户手册（UM5201 V0.8.8） | `../资料/SF32LB52x-用户手册.pdf` |
| SF32LB52x 用户手册（UM5201 V0.8.5，下载原文件） | `../资料/UM5201-SF32LB52x-用户手册 V0p8p5.pdf` |

### 在线

| 文档 | 链接 |
| --- | --- |
| 芯片规格书（中文） | <https://downloads.sifli.com/user%20manual/DS5201-SF32LB52x-%E8%8A%AF%E7%89%87%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6%20V2p5p3.pdf> |
| 用户手册（中文） | <https://downloads.sifli.com/docs/user%20manual/SF32LB52x/UM5201-SF32LB52x-%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C%20V0p8p8.pdf> |
| 模组规格书 | <https://downloads.sifli.com/silicon/DS5203-SF32LB52-MOD-1%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6%20V0p2.pdf> |

### 外设数据手册

| 器件 | 用途 | 获取 |
| --- | --- | --- |
| CO5300AF-01 | AMOLED 驱动 | 立创资料包 / 厂商 |
| FT6146-M00 | 电容触摸 | 立创资料包 / 厂商 |
| BV6802W | AMOLED 电源 | 立创资料包 |
| LSM6DS3TR-C | 6 轴 IMU | ST 官网 |
| MMC5603NJ | 3 轴磁力计 | MEMSIC 官网 |
| LTR-303ALS-01 | 环境光 | LITE-ON 官网 |
| SY5320 / SY6103 / LP5240 / ETA5055 | 电源/充电/LDO | 立创资料包 / 厂商 |

---

## 4. 软件与板级配置

| 资源 | 路径 / 链接 |
| --- | --- |
| SiFli SDK 板级配置 | `/home/sf/SiFli-SDK/main/customer/boards/sf32lb52-lchspi-ulp` |
| SiFli SDK 板级说明 | `/home/sf/SiFli-SDK/main/customer/boards/sf32lb52-lchspi-ulp/doc/index.md` |
| SiFli SDK 例程 | `/home/sf/SiFli-SDK/main/example/` |
| openvela 黄山派板级 | `/home/sf/openvela/vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi` |
| openvela 板级 README | <https://github.com/open-vela/vendor_sifli/blob/dev-ai-contest-2026/boards/sf32lb52/lckfb_huangshan_pi/README_zh-cn.md> |
| openvela 开发板列表 | <https://doc.openvela.com/document?id=209&version=trunk&language=cn> |
| openvela 文档 | <https://doc.openvela.com/> |
| SF32LB52 预编译库 | <https://github.com/open-vela/libs_sifli_sf32lb52> |
| 本仓库 OpenVela 笔记 | `../openvela/README.md` |

---

## 5. 本地可视化与整理

| 文件 | 说明 |
| --- | --- |
| `index.html` | 可交互硬件页（含原理图页签） |
| `overview.svg` | 系统级连接图 |
| `schematic.md` | 核心板原理图 V1.2 页索引与关键核对 |
| `schematic/` | 原理图第 1–8 页 PNG（180 DPI） |
| `pinmap.csv` | 120 行引脚表 |
| `pinmap.md` | Markdown 引脚表 |
| `../04-硬件与软件地图.md` | 电源、信号链、启动链、构建/烧录 |
| `../demos/hello_world/` | 第一个 SiFli SDK demo |
| `../progress/2026-11-29-OpenVela环境搭建.md` | openvela O0 记录 |
| `../progress/2026-11-29-OpenVela-O1外设自检.md` | openvela O1 记录 |

---

## 6. 工具

| 工具 | 用途 | 位置 |
| --- | --- | --- |
| SiFli-SDK-CodeKit | VS Code 一键开发 | 扩展市场 |
| SifliTrace | 串口日志/复位 | `SiFli-SDK/tools/SifliTrace` |
| Impeller | 固件烧录 | `SiFli-SDK/tools/Impeller` |
| sftool | 串口烧录 | `~/.local/bin/sftool` / `~/.sifli/tools/sftool` |
| 逻辑分析仪 | I2C/SPI/QSPI/WS2812 时序 | 自备 |
| 电流表/功耗仪 | 低功耗测量 | 自备 |

---

## 7. 下载与核对清单

- [x] 核心板原理图 V1.2 PDF 已归档（`资料/SCH_黄山派核心板_SCH_V1.2_2026-11-29.pdf`）
- [x] 模组规格书 V0.2 下载原文件已归档
- [ ] 完整 PCB / BOM / 屏幕板原理图本地归档
- [ ] 核对实物板卡版本与原理图版本（V1.0 / V1.2）
- [ ] 核对充电 IC（SY6103 / AW32001）与 PA01 用途
- [ ] 补充板卡正反面、接口、跳线照片到 `hardware/assets/`
- [ ] 更新 `pinmap.csv`（如发现文档与实际丝印不一致）
- [ ] 在 `index.html` 的资源页补充新链接

> 说明：PDF 内容未由 AI 直接解析；以上按文件名、版本和大小登记。若需要核对某页网络，请把该页截图或可复制文本发给 AI。

---

## 8. 维护说明

- 引脚表由 `scripts/render_hardware.py` 从板卡指南自动解析，修改源文档后重新运行脚本。
- 资源和链接变更直接编辑本文件与 `scripts/render_hardware.py` 的 HTML 模板。
- 大文件不要直接提交到 Git；放在 `资料/` 并更新 `.gitignore` 或按需使用 Git LFS。