---
permalink: sifli-learn/readme
---

# 思澈黄山派 · 第一性原理学习计划

> **目标**：不从背 API 开始，而是从「计算、存储、交互、并发、显示、能量」六个不变量出发，用 12 周把一块立创·黄山派开发板做成可演示的智能手表原型。

---

## 这个文件夹是什么

这里是一套**可以执行、可以验收、可以复盘**的学习资料，不是一份“课程清单”。

| 文件 | 用途 |
| --- | --- |
| `README.md` | 总览、快速导航、12 周一览 |
| `01-第一性原理.md` | 从物理与计算的基本事实推导出课程结构 |
| `02-学习计划.md` | 12 周逐周目标、实验、验收标准、资源 |
| `03-资料库.md` | 官方文档、SDK 例程、PDF、工具、社区，按阶段整理 |
| `04-硬件与软件地图.md` | 板卡资源、引脚、电源树、启动链、构建/烧录/日志 |
| `05-项目库.md` | 毕业项目、迷你项目、评分标准 |
| `07-OpenVela学习路线.md` | 从 RT-Thread 迁移到 openvela / NuttX 的 10 周路线 |
| `checklist.md` | 可打印的进度清单 |
| `logs/模板.md` | 每周复盘模板 |
| `roadmap.mmd` / `roadmap.svg` | 学习路线图（Mermaid 源文件 + 本地渲染 SVG） |
| `timeline.mmd` / `timeline.svg` | 12 周时间线（Mermaid 甘特图源文件 + SVG） |
| `principles.svg` | 第一性原理六要素可视化 |
| `scripts/render_roadmaps.py` | 生成本地 SVG 的脚本（无第三方依赖） |
| `index.html` | 可视化总览页，可离线打开 |
| `assets/` | 板卡框图等本地资料 |
| `资料/` | 芯片/模组/用户手册 PDF 本地副本（已纳入 Git） |
| `scripts/fetch_docs.sh` | 重新下载官方 PDF |
| `progress/` | 按日期存档的学习进度与复盘 |
| `openvela/` | OpenVela 工作区笔记、构建/烧录/串口脚本、自建应用 |
| `openvela/apps/` | NuttX 自建应用源码（`hspi_demo`）与同步脚本 |
| `openvela-repowiki/` | 板级 BSP 的 Repowise 索引、32 页代码 Wiki、查询手册 |
| `hardware/` | 硬件系统图、完整引脚表、电源树、官方资料下载入口 |

> 打开 `index.html` 可以看到带进度勾选的可视化路线图；所有勾选保存在浏览器本地。

## 当前进度

- **2026-11-29 · P0**：环境搭建、`hello_world` 编译、Windows/WSL 双路径烧录、串口验证、usbipd 自动重连。详见 [progress/2026-11-29-环境与第一个Demo.md](progress/2026-11-29-环境与第一个Demo.md)。
- **2026-11-29 · OpenVela O0**：复用 `/home/sf/openvela` 工作区，补齐 git-lfs / Zig host 工具，构建并 460800 烧录，NSH、8 MB PSRAM、LVGL 全部验证通过。详见 [progress/2026-11-29-OpenVela环境搭建.md](progress/2026-11-29-OpenVela环境搭建.md)。
- **2026-11-29 · OpenVela O1（部分）**：`/dev`、`fb`、ADC、RTC、LVGL、`ostest` 多数子系统通过；按键用户态事件与 I2C 用户态扫描待查。详见 [progress/2026-11-29-OpenVela-O1外设自检.md](progress/2026-11-29-OpenVela-O1外设自检.md)。
- **2026-11-29 · 进度总览**：O0 闭环，O1 部分通过，O2 未开始；下一步是 O1 收尾 + `hspi_demo`。详见 [progress/2026-11-29-OpenVela学习进度总览.md](progress/2026-11-29-OpenVela学习进度总览.md)。
- **2026-11-29 · RepoWiki**：用 Repowise 建立板级 BSP 索引，导出 32 页 Markdown 代码 Wiki，并接入 OpenCode MCP。入口见 [openvela-repowiki/README.md](openvela-repowiki/README.md)。
- **2026-11-29 · OpenVela O2 起步**：`hspi_demo` 跑通（ADC + 按键 + POSIX 消息队列 + NSH 命令）；`ostest` 300 秒完整通过。详见 [progress/2026-11-29-OpenVela-O2-hspi_demo.md](progress/2026-11-29-OpenVela-O2-hspi_demo.md)。

## 硬件资源

![黄山派硬件系统图](hardware/overview.svg)

- 交互式硬件页：[hardware/index.html](hardware/index.html)
- 原理图页索引：[hardware/schematic.md](hardware/schematic.md)（V1.2，9 页，含第 1–8 页 PNG）
- 完整引脚表：[pinmap.csv](hardware/pinmap.csv)（120 行：模组 68 + 30p 30 + 22p 22）
- 官方资料下载：立创黄山派教程 / [下载中心](https://wiki.lckfb.com/zh-hans/hspi-sf32lb52/download-center.html) / [百度网盘（提取码 `ew73`）](https://pan.baidu.com/s/1vZOxqFtBuWrd3VZKQWHyVw?pwd=ew73)
- 资源清单：[hardware/resources.md](hardware/resources.md)

> 系统级连接示意，非电气原理图；完整网络、器件参数和 PCB 以官方原理图/设计文件为准。

## 知识库 MCP

已安装 **Basic Memory**（本地 Markdown 知识库），并把本仓库作为 `sifli-learn` 项目索引。安装、中文检索配置、工具说明见 [03-资料库.md](03-资料库.md) 第 11 节；实测记录见 [progress/2026-11-29-知识库MCP配置.md](progress/2026-11-29-知识库MCP配置.md)。

PDF 阅读使用 **pdf-mcp**（PyMuPDF）：可提取文本/目录、全文搜索、渲染页面 PNG。安装与工具见 [03-资料库.md](03-资料库.md) 第 13 节；原理图页索引见 [hardware/schematic.md](hardware/schematic.md)。

---

## 60 秒认识黄山派

- **板卡**：立创·黄山派 V1.0.0（仓库文档标注；立创开源硬件页面为 V1.2），智能手表/手环原型板
- **模组**：SF32LB52-MOD-1-N16R8
- **SoC**：SF32LB525UC6
  - HCPU：Cortex-M33+ @ 240 MHz，32 KB I$ + 16 KB D$
  - LCPU：Cortex-M33+ @ 24 MHz
  - SRAM：512 KB（HCPU）+ 64 KB（LCPU）
  - 合封：8 MB OPI-PSRAM（144 MHz）+ 16 MB QSPI-NOR（72 MHz）
- **显示**：1.85 英寸 AMOLED，390 × 450，800 cd/m²
  - 驱动 IC：CO5300AF-01；Power IC：BV6802W；触摸 IC：FT6146-M00
  - QSPI 显示接口，电容触摸（I2C）
- **音频**：板载 MEMS MIC、模拟音频输出、Class-D 功放、GH-1.25 喇叭接口
- **传感器**：LSM6DS3TR-C（6 轴 IMU）、MMC5603NJ（3 轴磁力计）、LTR-303ALS-01（环境光）
- **无线**：双模蓝牙 6.3
- **其他**：USB-C UART（CH340N）、TF 卡、RGB LED（SK6812MINI-HS）、马达驱动、2 个按键、30p 扩展排针
- **SDK**：SiFli-SDK 2.x（RT-Thread + SCons + Kconfig）
- **板级名称**：`sf32lb52-lchspi-ulp`
- **默认日志波特率**：`1,000,000`

> 本机已安装 SDK：`/home/sf/SiFli-SDK/main`；已连接 CodeKit MCP，可直接构建、烧录、读串口。

---

## 今天就能开始（约 30 分钟）

1. **检查硬件**：30p 排针的 5–6、7–8、11–12 用跳线帽短接；用能传数据的 USB-C 线连接板子。
2. **编译第一个工程**：
   ```bash
   cd /home/sf/SiFli-SDK/main/example/get-started/hello_world/rtt/project
   scons --board=sf32lb52-lchspi-ulp -j8
   ```
3. **烧录**：
   ```bash
   build_sf32lb52-lchspi-ulp_hcpu/uart_download.sh
   # 按提示输入 /dev/ttyUSB0
   ```
4. **看日志**：串口工具打开 `/dev/ttyUSB0`，波特率 `1000000`，按 RTS 复位，看到 `Hello world!` 即闭环。
5. **用 CodeKit MCP 再来一次**：`sifli_project_getState` → `sifli_build_compile` → `sifli_build_download` → `sifli_serial_connect` → `sifli_serial_read`。

> 如果卡住，先看 `04-硬件与软件地图.md` 的“常见硬件/环境坑”，再按 `02-学习计划.md` 的求助顺序排查。

---

## 学习主张（第一性原理）

1. **先问“要解决什么问题”，再问“SDK 提供什么 API”**。  
   API 会变，问题不会变：状态放在哪、信号怎么传、时间怎么调度、能量怎么花。
2. **每个模块都走四步**：原理 → 接口 → 实验 → 度量。  
   没有测量的“学会”只是熟悉。
3. **每阶段必须有可验收的产物**。  
   不以“看完了”为标准，以“能演示、能解释、能复现”为标准。
4. **先跑通最小闭环，再逐层替换成自己写的代码**。  
   先让屏幕亮，再让屏幕按你的意思亮。
5. **一次只改一个变量**。  
   嵌入式调试里，最贵的不是代码，是“不知道哪一处改动导致的”。

---

## 路线图

![学习路线图](roadmap.svg)

![12 周时间线](timeline.svg)

> 可视化说明：路线图与时间线用 Mermaid 语法定义（`.mmd`），并由 `scripts/render_roadmaps.py` 在本地渲染为 SVG。  
> 这样做是因为在线 Mermaid 服务缺少中文字体时会把节点压窄；本地脚本按固定画布排版，中文显示更稳定。  
> 想在线编辑 Mermaid，可把 `.mmd` 内容粘贴到 <https://mermaid.live/>。

![第一性原理六要素](principles.svg)

---

## 12 周一览

| 周 | 阶段 | 核心问题 | 产物 / 验收 |
| --- | --- | --- | --- |
| 1 | P0 看懂系统 | 程序从哪启动？工具链怎么闭环？ | 独立构建、烧录、读到 1 Mbps 启动日志 |
| 2 | P1 GPIO 与时间 | 如何输出、输入、响应中断？ | 按键切换 RGB 灯效，响应 < 50 ms |
| 3 | P2 总线 | 如何与传感器、TF 卡、PC 通信？ | 100 Hz 传感器采集 + TF 卡读写 |
| 4 | P2 并发 | 如何让多件事“同时”发生？ | 三线程数据管道，2 小时不掉样 |
| 5 | P3 显示 | 一帧画面如何到屏幕？ | QSPI AMOLED 点亮，LVGL Hello |
| 6 | P3 GUI | 如何做出可用的手表界面？ | 390×450 表盘 ≥ 30 fps，触摸可用 |
| 7 | P4 音频 | 声音如何采样、传输、播放？ | 录音 5 s、回放、FFT 验证 |
| 8 | P4 传感器融合 | 如何从原始数据得到“动作”？ | 计步 + 抬腕亮屏 demo |
| 9 | P5 BLE | 如何让手机与板子对话？ | 手机连接、20 Hz 通知、控制 LED |
| 10 | P5 BLE+OTA | 如何稳定连接并远程升级？ | ANCS 通知 + OTA 成功 |
| 11 | P6 低功耗 | 电流花在哪里？ | 电流剖面表 + 续航估算 |
| 12 | P6 产品化 | 如何把 demo 变成产品？ | 5 分钟演示 + 30 分钟稳定 + 报告 |

---

## 时间投入

| 模式 | 周期 | 每周投入 | 适合 |
| --- | --- | --- | --- |
| 标准 | 12 周 | 8–10 h | 有 C 语言基础、想系统掌握 |
| 速成 | 6 周 | 18–20 h | 有嵌入式经验、赶项目 |
| 深度 | 20 周 | 5–6 h | 基础较弱、需要补计算机体系结构 |

> 时间不是硬约束，**验收标准才是**。如果某一周没达标，宁可延长，不要“打卡式”前进。

---

## OpenVela 迁移路线（新增）

思澈已在 openvela 的 `dev-ai-contest-2026` 分支提供黄山派板级适配：

- 板级路径：`vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi`
- 推荐 config：`.../configs/nsh`
- 启动架构：SFBL + 平面 XIP，镜像烧到 `0x12010000`
- 默认支持：AMOLED、触摸、按键、ADC、RTC、WDT、TIM、NOR、USB CDC、UART
- 需验证：音频、BLE、PM、OTA

**10 周路线**：O0 环境与 NSH → O1 板级/VFS → O2 NuttX 应用 → O3 LVGL 表盘 → O4 传感器/电源 → O5 连接/框架/AI → O6 产品化。  
完整目标、命令、验收与风险见 [07-OpenVela学习路线.md](07-OpenVela学习路线.md)。

![OpenVela 学习路线图](openvela-roadmap.svg)

![OpenVela 10 周时间线](openvela-timeline.svg)

> 建议：openvela 学 OS/UI，SiFli SDK 继续保硬件/音频/BLE；两条路线并行，等上游补齐后再全面切换。

---

## 怎么使用

1. **先读** `01-第一性原理.md`，在纸上写下你已知/未知的部分。
2. **按周执行** `02-学习计划.md`，每完成一项就在 `checklist.md` 勾选。
3. **查资料** 用 `03-资料库.md`；**查硬件/软件细节** 用 `04-硬件与软件地图.md`。
4. **做项目** 从 `05-项目库.md` 选；毕业项目建议做「HSPI Watch」。
5. **迁移 openvela** 读 `07-OpenVela学习路线.md`，先跑通 O0（构建、烧录、NSH）。
6. **每周复盘** 复制 `logs/模板.md` 为 `logs/week-01.md`，记录预测、实验、数据、解释。
7. **看可视化** 打开 `index.html`，勾选进度，形成正反馈。

---

## 本机 AI 结对开发（CodeKit MCP）

黄山派 VS Code 扩展提供的 CodeKit MCP 已连接，学习时可以这样用：

| 目的 | CodeKit 工具 |
| --- | --- |
| 查看当前工程/SDK/板卡/串口状态 | `sifli_project_getState` |
| 列出 SDK、板卡、模板 | `sifli_sdk_list`、`sifli_board_list`、`sifli_project_listTemplates` |
| 选择板卡 | `sifli_board_select({ boardName: "sf32lb52-lchspi-ulp" })` |
| 编译 / 重编 | `sifli_build_compile`、`sifli_build_rebuild` |
| 烧录 | `sifli_build_download` |
| 串口连接 / 读取 / 写入 | `sifli_serial_connect`、`sifli_serial_read`、`sifli_serial_write` |
| 打开串口监视器 | `sifli_monitor_open` |

**建议的 AI 使用姿势**：

- 让 AI 先读状态，再动手：`先调用 sifli_project_getState，告诉我当前板卡和串口`
- 每次只让 AI 改一个变量，并给出**预期结果**和**验证方法**
- 构建失败时，把完整错误日志贴给 AI，要求“先解释根因，再给最小修改”
- 烧录后必须自己看串口日志/现象，不把“AI 说成功”当成功

> 具体工具名以当前会话的 CodeKit 工具目录为准；不要凭记忆调用不存在的工具。

---

## 学习契约

- [ ] 每周至少 1 次可运行的提交（Git）
- [ ] 每周 1 篇复盘，包含预测与实测的差异
- [ ] 每个实验先写“预期现象”，再上电
- [ ] 不跳过阶段验收门槛
- [ ] 遇到问题先做最小复现，再求助