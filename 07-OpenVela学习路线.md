---
permalink: 07-open-vela-学习路线
---

# OpenVela 学习路线：从 RT-Thread 迁移到 openvela / NuttX

> **定位**：这不是从零开始的另一套课程，而是把已有的黄山派硬件知识、C 语言、LVGL、调试方法迁移到 openvela。
>
> **标准周期**：10 周 × 8–10 小时/周。  
> **前置条件**：完成现有计划的 P0（能编译、烧录、看串口日志）；没完成就先补 1 周 P0。  
> **目标**：在黄山派上完成一个可演示的 **OpenVela Watch**：NSH 启动、板级外设自检、NuttX 应用、LVGL 表盘、传感器/电源数据，连接/音频按官方支持度选做。
>
> **当前进度（2026-11-29）**：O0 已通过，O1 基本通过（按键待电池复测），O2 MVP 已起步。  
> 现状、缺口和两周冲刺见 [progress/2026-11-29-OpenVela学习进度总览.md](progress/2026-11-29-OpenVela学习进度总览.md)；O1 逐项证据见 [openvela/peripheral-check.md](openvela/peripheral-check.md)；板级代码索引见 [openvela-repowiki/README.md](openvela-repowiki/README.md)。

---

## 1. 先确认事实：黄山派 openvela 支持现状

以下信息来自 openvela 官方 `vendor_sifli` 仓库的黄山派板级 README（`dev-ai-contest-2026` 分支）：

| 项目 | 事实 |
| --- | --- |
| 板级路径 | `vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi` |
| 推荐 config | `vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh` |
| 可用分支 | **仅 `dev-ai-contest-2026`**；`trunk` / `dev` 尚未合入芯片层依赖 |
| 构建系统 | CMake + Ninja + Kconfig；也可用 openvela 的 `./build.sh` |
| 镜像 | `cmake_out/lckfb_huangshan_pi/nuttx.bin`（约 1.5 MB） |
| 烧录地址 | NOR `0x12010000` |
| 启动架构 | SFBL ROM bootloader + 平面 XIP；**没有独立 bootloader / 分区表** |
| 串口 | UART1 / CH340N，`1,000,000 8N1`，RTS 直连复位 |
| 已列出的外设 | CO5300 AMOLED、FT6146 触摸、AW32001 充电、KEY1/KEY2、ADC0、RTC、看门狗、硬件定时器、16 MB NOR、USB CDC ACM、UART1 |
| 音频 | 板级 README 未列入默认支持；`vendor_sifli` 有 `feature/sf32lb52-audio-codec` 分支，需单独验证 |
| BLE | 板级 README 未列入默认支持；需检查 `libs_sifli_sf32lb52` / vendor 分支 |
| 电源管理 | 未列入默认支持；需验证 NuttX PM 与板级实现 |

> **重要**：openvela 的黄山派适配目前是“比赛分支 + 板级 bring-up”状态，不是 `trunk` 稳定主线。学习时要**锁定分支和 commit**，不要假设所有外设都已支持。
>
> **对照参考板**：`vendor/sifli/boards/sf32lb52/sf32lb52_lchspi_ulp/configs/nsh`。黄山派与思澈 SF32LB52-LCHSPI-ULP 参考设计硬件等价；如果 LCKFB board config 出问题，可用它判断是“板级配置”还是“芯片层依赖”问题。

### 早期踩坑记录（历史参考）

2026 年 6 月的 openvela AI 硬件大赛队伍记录过：

- `chip/Make.defs:76: ipc_queue/Make.defs: No such file or directory`
- `-mfloat-abi=hard` 与架构/FPU 不匹配
- `bf0_hal.h`、`register.h`、`core_cm33.h`、`mem_map.h` 等 HAL/CMSIS 头文件缺失
- 批量软链接 workaround 污染 `chip.h`，导致 `Too many levels of symbolic links`

这些记录对应的分支/版本可能已经修复；官方板级 README 现在给出了明确的构建路径。**如果遇到类似错误**：

1. 确认 `repo` 分支是 `dev-ai-contest-2026`，不是 `dev` / `trunk`；
2. 重新 `repo sync`，确认 `vendor/sifli` 与 `libs_sifli_sf32lb52` 已同步；
3. 使用官方 board config，不要手改 `nuttx/` 或 `vendor/sifli/`；
4. 不要用批量软链接；先查官方 README / issue。

---

## 2. 迁移地图：哪些能力可以复用

| 已有能力 | 迁移到 openvela | 说明 |
| --- | --- | --- |
| C 语言、Git、调试方法 | ✅ 直接复用 | 读日志、最小复现、版本管理 |
| 电源树、引脚、屏幕、触摸、传感器 | ✅ 直接复用 | 硬件不会变 |
| GPIO / I2C / SPI / QSPI / UART 时序 | ✅ 直接复用 | 只是换了一套驱动/设备节点 |
| LVGL 控件、样式、布局 | ✅ 大部分复用 | 换 LVGL 集成方式与显示驱动 |
| RT-Thread 线程/IPC | 🔄 概念复用，API 换 | NuttX task/pthread、semaphore、queue |
| RT-Thread 设备框架 | 🔄 换为 NuttX VFS | `/dev/*` + `open/read/write/ioctl` |
| SCons + Kconfig | 🔄 换为 CMake + Ninja + Kconfig | openvela 用 `build.sh` / CMake |
| FinSH `msh />` | 🔄 换为 NSH `nsh>` | 命令不同，思路相同 |
| SiFli HAL / SDK API | ❌ 不直接复用 | 改用 `vendor_sifli` 板级/芯片驱动 |
| SiFli DFU / ftab 分区 | ❌ 不适用 | openvela 黄山派是平面 XIP，无分区表 |
| BLE / 音频 / PM | ⚠️ 需验证 | 默认板级 README 未列出，可能需 vendor 分支 |

**一句话**：硬件、C、LVGL、调试方法都能带走；要重新学的是 **NuttX 内核接口、VFS、CMake/manifest、NSH 和板级 BSP**。

---

## 3. 学习目标（能力模型）

完成本路线后，你应该能：

1. 从零 `repo init/sync` 一个 openvela 工作区，锁定正确分支；
2. 用 `build.sh` / CMake 构建黄山派 `nsh` 镜像；
3. 用 `sftool` 烧录 `nuttx.bin@0x12010000`，用 `picocom` 正确复位并进入 NSH；
4. 解释 NuttX 的任务、VFS、设备节点、NSH builtin；
5. 写一个能通过 NSH 启动的 C 应用，读写 `/dev/*`；
6. 在黄山派上跑 LVGL 表盘，处理触摸；
7. 通过 I2C 读取传感器，做数据展示；
8. 对音频/BLE/PM 的支持度做验证，能给出“支持/不支持/需要哪个分支”的结论；
9. 完成一个可复现的 OpenVela Watch 演示和技术报告。

---

## 4. 10 周路线总览

| 阶段 | 周次 | 主题 | 核心问题 | 门槛 |
| --- | --- | --- | --- | --- |
| O0 | 1 | 迁移认知与环境 | openvela 怎么构建、怎么启动？ | G-O0 |
| O1 | 2 | 板级外设与 VFS | `/dev/*` 如何对应硬件？ | G-O1 |
| O2 | 3–4 | NuttX 应用与并发 | 如何写一个 NSH 可启动的应用？ | G-O2 |
| O3 | 5–6 | 显示、触摸与 LVGL | 一帧画面如何到 AMOLED？ | G-O3 |
| O4 | 7 | 传感器、电源与多媒体 | 传感器/电池怎么接进 NuttX？音频是否可用？ | G-O4 |
| O5 | 8 | 连接、应用框架与 AI | BLE/quickapp/AI 哪些可用？ | G-O5 |
| O6 | 9–10 | 产品化与毕业项目 | 如何做成可演示的 OpenVela Watch？ | G-O6 |
| Capstone | 10+ | OpenVela Watch | 系统集成与复盘 | 毕业验收 |

### 时间模式

| 模式 | 周期 | 每周投入 | 适合 |
| --- | --- | --- | --- |
| 标准 | 10 周 | 8–10 h | 已完成 P0，想系统迁移 |
| 速成 | 6 周 | 18–20 h | 有 NuttX/Linux 基础，赶项目 |
| 深度 | 14 周 | 5–6 h | 想补 NuttX 内核、驱动移植、CMake |

---

# O0｜第 1 周：迁移认知与环境

**目标**：把 openvela 工作区跑起来，看到 `nsh>`，并确认板级识别正确。

### 读（2 h）

- 官方黄山派板级 README：`vendor_sifli/boards/sf32lb52/lckfb_huangshan_pi/README_zh-cn.md`
- openvela 快速开始：`docs/quickstart/openvela_ubuntu_quick_start.md`
- NuttX 架构概览：任务、VFS、设备节点、NSH
- 本仓库 `04-硬件与软件地图.md`（硬件部分仍然适用）

### 做（6 h）

1. 安装 `repo`、CMake、Ninja、`arm-none-eabi-gcc`、Python 3.10+。
2. 初始化工作区（**锁 `dev-ai-contest-2026`**）：

   ```bash
   mkdir -p ~/openvela && cd ~/openvela
   repo init -u https://github.com/open-vela/manifests.git \
     -b dev-ai-contest-2026 -m openvela.xml \
     --repo-url=https://mirrors.tuna.tsinghua.edu.cn/git/git-repo/ --git-lfs
   repo sync -c -j8
   ```

3. 编译黄山派 NSH：

   ```bash
   ./build.sh vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh --cmake -j8
   ```

   或直接 CMake：

   ```bash
   cmake -B cmake_out/lckfb_huangshan_pi -S "$PWD/nuttx" -GNinja \
     -DBOARD_CONFIG=../vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh \
     -DEXTRA_FLAGS="-Wno-cpp -Wno-deprecated-declarations"
   cmake --build cmake_out/lckfb_huangshan_pi
   ```

4. 烧录（WSL 已直通 `/dev/ttyUSB0`）：

   ```bash
   sftool -c SF32LB52 -p /dev/ttyUSB0 -b 1000000 \
     --before default_reset --after soft_reset \
     write_flash cmake_out/lckfb_huangshan_pi/nuttx.bin@0x12010000
   ```

5. 打开串口（**必须让 RTS 保持 deasserted**）：

   ```bash
   picocom -b 1000000 --noreset --lower-rts --lower-dtr /dev/ttyUSB0
   ```

### 验收（G-O0）

- [x] 串口出现 `SFBL`，随后进入 `NuttShell (NSH)`
- [x] `nsh> uname -a` 显示 `NuttX ... arm ...`（本机为 `arm nsh`）
- [x] `nsh> free` 能看到约 8 MB PSRAM 进入用户堆（本机 8,677,672 B）
- [x] `nsh> ls /dev` 能看到 `fb0`、`input0`、`buttons`、`i2c1`、`adc0`、`rtc0`、`console` 等
- [x] 记录分支、commit、构建命令、烧录命令、启动日志

> **2026-11-29 本机已通过**：构建成功，460800 烧录成功，NSH、8 MB PSRAM、390×450 LVGL 均验证。记录见 `../openvela/README.md` 和 `../progress/2026-11-29-OpenVela环境搭建.md`。

### 交付物

`openvela/workspace-notes.md`：环境版本、分支/commit、构建日志、烧录日志、NSH 截图。

---

# O1｜第 2 周：板级外设与 VFS

**目标**：理解 NuttX 的 `/dev/*` 设备模型，并把黄山派支持的外设逐个验证。

### 读（2 h）

- 板级 README 的“支持的外设”和 GPIO 表
- `vendor_sifli/boards/sf32lb52/lckfb_huangshan_pi/src/` 下的 `bsp_*`、`sifli_ap.c`
- NuttX VFS 文档：文件描述符、`read/write/ioctl`、驱动注册

### 做（6 h）

在 NSH 中依次执行并记录：

```text
nsh> ls /dev
nsh> uname -a
nsh> free
nsh> ps
nsh> fb
nsh> buttons 5
nsh> adc -n 1
nsh> date
nsh> i2c dev 0x10 0x77
nsh> i2c dev 0x40 0x4f
nsh> ostest
```

- `fb`：在 AMOLED 上画嵌套矩形
- `buttons 5`：按 KEY1/KEY2，观察事件
- `adc -n 1`：读 ADC
- `i2c dev`：确认 FT6146 和 AW32001 的 ACK
- `ostest`：NuttX 内核回归测试（先跑一次，建立基线）

### 验收（G-O1）

- [x] 能解释 `/dev/fb0`、`/dev/input0`、`/dev/buttons`、`/dev/i2c1`、`/dev/adc0`、`/dev/rtc0` 分别对应什么硬件
- [ ] 所有板级 README 列出的外设至少验证一次（部分通过：fb/ADC/RTC/LVGL/触摸节点 OK；按键事件、I2C 用户态扫描待查）
- [ ] 能说出一个应用如何通过 `open/read/ioctl` 使用这些节点
- [x] 记录 `ostest` 结果（约 120 秒，未见失败；在 `nxevent` 处超时中断）

> **2026-11-29 本机部分通过**：`fb` 390×450/16bpp，`adc` channel 5 = 3326，RTC 在走，
> `/dev` 26 个节点；`buttons` 驱动已加载但用户态未捕获按下事件，`i2c` 用户态扫描
> 受内核驱动占用。详见 `../progress/2026-11-29-OpenVela-O1外设自检.md`。
>
> **两个已定位的文档/方法问题**：
> 1. 板级 README 写 KEY1/KEY2，但驱动只注册 **KEY2（PA43）**；KEY1（PA34）是 `PWRKEY`，未注册。
>    KEY2 电路切的是 **VBAT**，没电池/ VBAT 未建立时按下也读不到高电平。
> 2. `/dev/i2c0` = 硬件 I2C1（触摸），`/dev/i2c1` = 硬件 I2C2（传感器 + 充电 IC）。
>    去掉 `-z` 后已确认 `0x29`、`0x30`、`0x49`、`0x6A` 四个地址；`lsm6dsl_reader` 有连续数据。
>
> 逐项证据表：`../openvela/peripheral-check.md`。

### 交付物

`openvela/peripheral-check.md`：每项命令、预期、实际、结论。

---

# O2｜第 3–4 周：NuttX 应用与并发

**目标**：写一个自己的 C 应用，注册到 NSH，能读设备节点并用任务/同步机制工作。

> **2026-11-29 已起步**：`openvela/apps/hspi_demo` 跑通（ADC 线程 + 按键线程 + POSIX
> 消息队列 + NSH 命令）。接下来补 2 小时稳定性、`ps`/`free` 对比和接电池后的按键复测。
> 详见 `../progress/2026-11-29-OpenVela-O2-hspi_demo.md`。

### 读（3 h）

- NuttX 任务与 pthread
- 信号量、消息队列、定时器
- VFS：`open/read/write/ioctl/close`
- NSH builtin 注册、Kconfig、CMake 应用入口

### 做（7 h）

1. 新建 `apps/hspi_demo`（或 `apps/hello_hspi`）：
   - 一个任务每 500 ms 读 `/dev/adc0`；
   - 一个任务监听 `/dev/buttons`；
   - 用信号量/消息队列把事件传给打印任务；
   - 注册 `hspi_demo` 到 NSH。
2. 在 `menuconfig` 中启用应用，重新构建。
3. 运行：

   ```text
   nsh> hspi_demo
   nsh> ps
   nsh> free
   ```

4. 连续运行 2 小时，观察 `ps`/`free` 是否稳定。

### 验收（G-O2）

- [ ] 应用能从 NSH 启动/退出
- [ ] 能读到 ADC/按键数据并打印
- [ ] 2 小时无死机、无持续内存增长
- [ ] 能解释任务、信号量、消息队列、VFS 的关系
- [ ] 代码通过 Git 提交，带 README

### 交付物

`openvela/apps/hspi_demo/` + `openvela/apps/README.md`。

---

# O3｜第 5–6 周：显示、触摸与 LVGL

**目标**：把 LVGL 跑起来，并做一个 390×450 的表盘。

### 读（3 h）

- 板级 `bsp_lcd_tp.c`、`co5300`、`sf32lb_lcd`、`ft6146`
- NuttX framebuffer 与 `/dev/fb0`
- openvela LVGL app / `lvgldemo`

### 做（7 h）

1. 运行：

   ```text
   nsh> fb
   nsh> lvgldemo widgets
   ```

2. 读 LVGL demo 的入口，理解它如何拿到 display/input 设备。
3. 新建 `apps/hspi_watch`：
   - 390×450 表盘：时间、日期、电量、步数；
   - 触摸切换页面；
   - 用 LVGL timer 更新时间。
4. 测 FPS、内存、触摸延迟；连续运行 30 分钟。

### 验收（G-O3）

- [ ] `lvgldemo widgets` 正常显示、触摸可用
- [ ] 自己的表盘 ≥ 30 fps
- [ ] 触摸坐标与显示一致
- [ ] 30 分钟无内存持续增长
- [ ] 能解释 framebuffer → LVGL flush → AMOLED 的数据路径

### 交付物

`openvela/apps/hspi_watch/` + 表盘截图/视频 + FPS 记录。

---

# O4｜第 7 周：传感器、电源与多媒体

**目标**：把 IMU/磁力计/光感/电池接进 NuttX；确认音频支持度。

### 读（2 h）

- 板级 I2C 总线与 `/dev/i2c1`
- LSM6DS3TR-C / MMC5603NJ / LTR-303ALS 数据手册
- AW32001 充电 IC、电池电压
- `vendor_sifli` 的 `feature/sf32lb52-audio-codec` 分支（如果要做音频）

### 做（6 h）

1. 用 `i2c` 命令扫描 I2C1，确认传感器地址。
2. 写一个用户态 I2C 读取程序，读 IMU `WHO_AM_I` 和加速度。
3. 做一个传感器页面：加速度/姿态/光感/电池电压。
4. 测 Active / Idle 电流（用 30p 排针 + 电流表）。
5. 音频：
   - 先确认默认 `dev-ai-contest-2026` 是否有音频设备节点；
   - 如果没有，切到 `feature/sf32lb52-audio-codec` 或记录“暂不支持”，不要阻塞主线。

### 验收（G-O4）

- [ ] 能读到至少一个 I2C 传感器的 ID 和连续数据
- [ ] 表盘/传感器页显示真实数据
- [ ] 有 Active/Idle 电流记录
- [ ] 音频支持度有明确结论（可用 / 需分支 / 暂不支持）
- [ ] 不把“未验证”写成“已支持”

### 交付物

`openvela/sensors-power.md` + 数据截图 + 支持度结论。

---

# O5｜第 8 周：连接、应用框架与 AI

**目标**：确认 BLE / quickapp / AI 在黄山派 openvela 上的可用性，并做一个最小 demo。

### 读（2 h）

- `libs_sifli_sf32lb52` 与 `vendor_sifli` 分支
- openvela quickapp / app framework 文档
- openvela AI 能力（如果比赛/文档提供）

### 做（6 h）

1. 检查 BLE：
   - 板级 README 是否列出 BLE？
   - `menuconfig` 是否有 BLE 栈选项？
   - 如果没有，记录“暂不支持”，不要硬改公共仓。
2. 跑 `quickapp/hello_quickapp` 或官方 app 示例（如果板级支持）。
3. 选一个方向做最小 demo：
   - A：BLE 串口/传感器通知（如果支持）；
   - B：quickapp UI（如果支持）；
   - C：AI bridge / 串口 JSON（电脑端 mock + 设备端显示）。
4. 输出支持矩阵：模块 / 分支 / 证据 / 结论。

### 验收（G-O5）

- [ ] 完成一个连接/应用框架/AI 的最小 demo，或给出明确的“不支持 + 需要什么”的结论
- [ ] 支持矩阵有证据（日志/截图/commit）
- [ ] 没有修改公共仓的临时 hack

### 交付物

`openvela/connectivity-matrix.md` + demo 代码/日志。

---

# O6｜第 9–10 周：产品化与毕业项目

**目标**：把前面的能力集成成 OpenVela Watch，并做到可复现。

### 做（8 h+）

1. 集成表盘 + 传感器页 + 电源数据 +（可选）连接/AI。
2. 加稳定性：看门狗、日志、异常重启、30 分钟测试。
3. 性能：FPS、内存、启动时间、任务 CPU。
4. 复现：从干净工作区按 README 重新构建、烧录、启动。
5. 复盘：RT-Thread 版与 openvela 版的差异、支持缺口、下一步。

### 验收（G-O6 / 毕业）

- [ ] 5 分钟演示脚本可完整运行
- [ ] 30 分钟稳定性测试通过
- [ ] 从干净工作区可复现构建/烧录
- [ ] 有 FPS/内存/电流数据
- [ ] 有支持矩阵与缺口说明
- [ ] 有代码仓库、README、复盘报告
- [ ] 能回答“为什么选 openvela / 哪些没做到 / 下一步怎么办”

### 毕业项目：OpenVela Watch

**MVP**：

- NSH 启动 + 板级自检
- 390×450 LVGL 表盘
- IMU/光感/电池数据页
- 触摸/按键交互
- 可复现构建与烧录
- 性能/内存/电流记录

**选做（按支持度）**：

- BLE 通知/传感器上传
- 音频录制/回放
- quickapp 应用形态
- AI 语音/视觉 bridge
- 低功耗待机

---

## 5. Day 1 快速开始（复制即用）

> 前提：WSL 已安装 `repo`、CMake、Ninja、arm-none-eabi-gcc、Python 3.10+；`/dev/ttyUSB0` 已通过 usbipd 直通。

```bash
# 1. 工作区
mkdir -p ~/openvela && cd ~/openvela
repo init -u https://github.com/open-vela/manifests.git \
  -b dev-ai-contest-2026 -m openvela.xml \
  --repo-url=https://mirrors.tuna.tsinghua.edu.cn/git/git-repo/ --git-lfs
repo sync -c -j8

# 2. 构建
./build.sh vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh --cmake -j8

# 3. 烧录
sftool -c SF32LB52 -p /dev/ttyUSB0 -b 1000000 \
  --before default_reset --after soft_reset \
  write_flash cmake_out/lckfb_huangshan_pi/nuttx.bin@0x12010000

# 4. 串口（必须保持 RTS deasserted）
picocom -b 1000000 --noreset --lower-rts --lower-dtr /dev/ttyUSB0
```

预期：

```text
SFBL
ABCD
...
NuttShell (NSH)
nsh> uname -a
NuttX 0.0.0 ... arm lckfb_huangshan_pi
nsh> free
...
nsh> lvgldemo widgets
```

### 如果失败

| 现象 | 先检查 |
| --- | --- |
| `ipc_queue/Make.defs` 缺失 | 分支是否 `dev-ai-contest-2026`；`repo sync` 是否完整 |
| `bf0_hal.h` / `core_cm33.h` 缺失 | 是否用了正确 board config；`vendor/sifli` 与 `libs` 是否同步 |
| LCKFB board config 编译失败 | 对照 `sf32lb52_lchspi_ulp/configs/nsh`，判断板级还是芯片层问题 |
| `-mfloat-abi=hard` 报错 | 不要手改公共仓；确认官方 board config / 工具链 |
| `sftool` 连接失败 | 重新插拔 USB；确认 RTS 复位；1 Mbps 失败可试 460800 / `--compat` |
| 只有 `SFBL` 反复重启 | 供电不足；换 5 V/2 A 或电池，别用弱 USB-A |
| 串口一直复位 | 串口工具占住 RTS；用 `picocom --noreset --lower-rts --lower-dtr` |
| 屏幕不亮 | 检查 22p FPC、供电、`fb` 命令、`bsp_lcd_tp.c` |
| 触摸无坐标 | I2C1 / FT6146 地址、INT/RST 引脚、`/dev/input0` |

---

## 6. 关键差异与坑

### 6.1 分支是硬约束

黄山派适配只在 `dev-ai-contest-2026`。`trunk` / `dev` 尚未合入芯片层依赖。学习期间固定：

```bash
repo manifest -r -o manifest-pinned.xml
```

把 `manifest-pinned.xml` 存进学习仓库，保证半年后还能复现。

### 6.2 没有分区表 / 没有独立 bootloader

openvela 黄山派是：

```text
SFBL (ROM) → 平面 XIP 镜像 @ 0x12010000
```

所以：

- 不要套用 SiFli SDK 的 `ftab` / DFU 流程；
- “OTA”不是默认能力，要做双 bank/自定义 bootloader 才能实现；
- 烧录就是 `nuttx.bin@0x12010000`，不要烧错地址。

### 6.3 RTS 直连复位

CH340N 的 RTS 直连 SF32LB52 复位。串口工具必须让 RTS 保持 deasserted：

```bash
picocom -b 1000000 --noreset --lower-rts --lower-dtr /dev/ttyUSB0
```

`screen` / `cu` 可能让芯片一直处于复位状态，避免使用。

### 6.4 构建系统换了

| SiFli SDK | openvela |
| --- | --- |
| `scons --board=...` | `./build.sh <board-config> --cmake -j8` |
| `Kconfig` + `proj.conf` | `menuconfig` + `savedefconfig` |
| 单工程 | `repo` 多仓库 workspace |
| `build_<board>_hcpu` | `cmake_out/<board>` |

### 6.5 音频 / BLE / PM 要单独验证

官方板级 README 当前列出的是显示、触摸、充电、按键、ADC、RTC、WDT、TIM、NOR、USB CDC、UART。  
音频、BLE、PM 没有列入默认支持，学习时按“验证任务”处理：

- 先查 `vendor_sifli` 分支（如 `feature/sf32lb52-audio-codec`）；
- 再查 `libs_sifli_sf32lb52`；
- 最后查 `menuconfig` 和 `/dev` 节点；
- 结论写成“支持 / 需要分支 / 暂不支持”，不要猜。

### 6.6 不要把临时 workaround 提交到公共仓

需要改 `nuttx/` / `vendor_sifli/` 时：

1. 先 fork；
2. 用最小 patch；
3. 走 PR / issue；
4. 学习仓库只记录 patch 和原因，不直接提交公共源码。

---

## 7. 支持矩阵（学习时持续更新）

| 模块 | 默认分支支持 | 证据 | 学习建议 |
| --- | --- | --- | --- |
| NSH / UART | ✅ 官方 README | `nsh>`、`/dev/console` | O0 必做 |
| AMOLED CO5300 | ✅ 官方 README | `fb`、`/dev/fb0` | O3 必做 |
| 触摸 FT6146 | ✅ 官方 README | `lvgldemo`、`/dev/input0` | O3 必做 |
| KEY1/KEY2 | ✅ 官方 README | `buttons 5`、`/dev/buttons` | O1 必做 |
| ADC / RTC / WDT / TIM | ✅ 官方 README | `/dev/adc0`、`/dev/rtc0` 等 | O1 必做 |
| NOR / USB CDC | ✅ 官方 README | `/dev/config0`、`/dev/ttyACM0` | O1 选做 |
| I2C 传感器 | ⚠️ 总线可用，驱动需自备 | `/dev/i2c1` + 数据手册 | O4 做 |
| 音频 | ⚠️ 未列入默认；有 feature 分支 | 待验证 | O4 选做 |
| BLE | ⚠️ 未列入默认 | 待验证 | O5 选做 |
| PM / 低功耗 | ⚠️ 未列入默认 | 待验证 | O4/O6 选做 |
| OTA | ❌ 默认无分区表 | 平面 XIP | 进阶/自定义 |

---

## 8. 项目库

| 项目 | 阶段 | 验收 |
| --- | --- | --- |
| NSH 外设自检脚本 | O0–O1 | 一条命令输出所有外设状态 |
| `hspi_demo` 应用 | O2 | NSH 启动，读 ADC/按键，2h 稳定 |
| LVGL 表盘 | O3 | 390×450，≥30 fps，触摸 |
| 传感器页面 | O4 | IMU/光感/电池真实数据 |
| BLE/quickapp/AI demo | O5 | 一个最小闭环或明确支持缺口 |
| OpenVela Watch | O6 | 5min 演示 + 30min 稳定 + 可复现 |

---

## 9. 评估标准（100 分）

| 维度 | 分值 | 说明 |
| --- | --- | --- |
| 系统启动与板级自检 | 20 | NSH、`/dev`、外设验证 |
| NuttX 应用与并发 | 20 | 任务、IPC、VFS、稳定性 |
| 显示与 LVGL | 20 | 表盘、触摸、FPS |
| 传感器/电源 | 15 | 真实数据、功耗记录 |
| 连接/音频/AI（选做） | 10 | 有则加分，无则写清缺口 |
| 文档与复现 | 15 | README、分支/commit、构建脚本、复盘 |

---

## 10. 资源

### 官方

- openvela 官网：<https://openvela.com/>
- openvela 文档：<https://doc.openvela.com/>
- openvela 文档源码：<https://github.com/open-vela/docs>
- 开发板支持列表：<https://doc.openvela.com/document?id=209&version=trunk&language=cn>
- 黄山派板级 README：<https://github.com/open-vela/vendor_sifli/blob/dev-ai-contest-2026/boards/sf32lb52/lckfb_huangshan_pi/README_zh-cn.md>
- vendor_sifli：<https://github.com/open-vela/vendor_sifli>
- manifests：<https://github.com/open-vela/manifests>
- SF32LB52 预编译库：<https://github.com/open-vela/libs_sifli_sf32lb52>
- NuttX 文档：<https://nuttx.apache.org/docs/latest/>

### 本仓库

- 硬件与引脚：`04-硬件与软件地图.md`
- 第一个 SiFli SDK demo：`demos/hello_world/`
- 现有 12 周计划：`02-学习计划.md`
- 知识库 MCP：`03-资料库.md` 第 11 节

### 历史参考（注意时效）

- openvela AI 大赛黄山派队伍记录：<https://github.com/open-vela/contest2026_039_weilaxinghe>
  - 早期构建 blocker、硬件 bring-up、串口/屏幕/触摸证据
  - 该仓库已归档；其中的问题可能已修复，只作为排错线索

---

## 11. 开始前的检查清单

- [ ] 已完成 P0：能编译/烧录/看日志
- [ ] WSL 有 `/dev/ttyUSB0`（usbipd 直通）
- [ ] 磁盘预留充足空间（openvela 多仓库 workspace 较大）
- [ ] 安装 `repo`、CMake、Ninja、arm-none-eabi-gcc、Python 3.10+
- [ ] 确认使用 `dev-ai-contest-2026` 分支
- [ ] 保存 `manifest-pinned.xml`
- [ ] 知道 RTS 复位、`picocom` 参数
- [ ] 接受“音频/BLE/PM 可能需要额外分支或暂不支持”的现实
- [ ] 设定 10 周时间盒；如果 O0 两周内没通过，先回到 SiFli SDK 继续硬件学习，等上游更新

> **建议**：先把 O0 的 `nsh>` 跑通，再决定是否全面切换。openvela 是长期方向，但当前黄山派适配仍在快速演进；**两条路线并行**（openvela 学 OS/UI，SiFli SDK 保硬件/音频/BLE）比“一刀切”更稳。