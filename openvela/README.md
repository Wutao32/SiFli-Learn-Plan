---
permalink: openvela/readme
---

# OpenVela 工作区（黄山派）

> **状态**：O0 已通过，O1 基本通过（按键待电池复测），O2 MVP 已起步（2026-11-29）。  
> 工作区：`/home/sf/openvela`（约 36 GB，`dev-ai-contest-2026` 分支）。  
> 路线图：`../07-OpenVela学习路线.md`；O1 证据与下一步：`peripheral-check.md`；  
> 板级代码 Wiki：`../openvela-repowiki/README.md`（Repowise，32 页）。

---

## 1. 本机实测结果

| 项目 | 结果 |
| --- | --- |
| 工作区 | `/home/sf/openvela` |
| 分支 | `dev-ai-contest-2026` |
| manifest | `14c1cd4`（2026-08-26） |
| 版本锁定 | `manifest-pinned.xml`（逐仓库 commit，45 KB） |
| vendor_sifli | `9c079ca`（2026-07-15） |
| nuttx | `76354c63785`（2026-07-14） |
| 板级 config | `vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh` |
| 构建 | `./build.sh ... --cmake -j8` ✅ |
| 镜像 | `cmake_out/lckfb_huangshan_pi_nsh/nuttx.bin` |
| 镜像大小 | 6.3 MB |
| Flash 占用 | 6,513,984 B / 16 MB（38.83%） |
| SRAM 占用 | 219,200 B / 512 KB（41.81%） |
| 烧录 | `sftool` @ `460800`，100% + 校验 ✅ |
| NSH | ✅ `nsh>` |
| PSRAM | ✅ `free` 显示 8,677,672 B 用户堆 |
| LVGL | ✅ 390×450、16 bpp、`/dev/fb0`、`/dev/input0` |
| 应用 | ✅ `vapp hap://app/com.application.lyra.demo` |

### NSH 启动日志（关键片段）

```text
SFBL
ABCD
ADC calibration data missing, use defaults
ADC calibration ratio=1068 offset=822
ADC /dev/adc0 init done, ret=0
INFO: LSM6DS3 test device registered as /dev/lsm6dsl0, INT=31
WARN: skip HAL_FLASH_Init during XIP bringup, NOR write/erase disabled
INFO: NOR MTD registered at /dev/config0 (offset=2464 blocks=1024)
vapp [8:100]

NuttShell (NSH)
nsh>
```

### 自检输出

```text
nsh> uname -a
NuttX  0.0.0 76354c63785 Oct 18 2026 16:51:35 arm nsh

nsh> free
      total       used       free    maxused    maxfree  nused  nfree name
    8677672     911792    7765880     912152    7686576   1114      2 Umem

nsh> ls /dev
/dev:
 adc0      buttons   config0   console   fb0       gpio0     gpio1
 gpio2     i2c0      i2c1      input0    lcd0      lsm6dsl0  mmcsd0
 null      pwm0      ram0      rtc0      spi1      timer0    ttyACM0
 ttyS0     urandom   watchdog0
```

`fb` 输出：

```text
VideoInfo:
      fmt: 11
     xres: 390
     yres: 450
  nplanes: 1
PlaneInfo (plane 0):
    fbmem: 0x60000010
    fblen: 351000
   stride: 780
  display: 0
      bpp: 16
```

`ps` 中可见：

```text
nsh_main
vapp hap://app/com.application.lyra.demo
hpwork / lpwork
```

---

## 2. 环境依赖与踩坑

### 2.1 `git-lfs` 缺失

`libs_sifli_sf32lb52` 的 `nsh_cmake/libgui_wrapper.a` 是 LFS 指针（真实文件 120 MB），
没有 `git-lfs` 时链接器会报：

```text
libgui_wrapper.a: file format not recognized; treating as linker script
```

解决：安装 `git-lfs 3.8.1`，在 `vendor/sifli/boards/sf32lb52/libs` 执行 `git lfs pull`。
脚本 `setup-host-tools.sh` 会自动处理。

### 2.2 缺少 host `cc` / `gcc`

系统没有 `gcc`/`make`，QuickJS 的 host 工具 `qjsc` 配置时报：

```text
ccache: error: Could not find compiler "cc" in PATH
```

解决：使用已安装的 **Zig 0.17.0** 作为 host C/C++ 编译器：

```text
~/.local/bin/cc      -> zig cc
~/.local/bin/c++     -> zig c++
~/.local/bin/gcc     -> zig cc
~/.local/bin/g++     -> zig c++
```

`setup-host-tools.sh` 会检测并创建这些 wrapper。

### 2.3 `gcc-ar` / `gcc-ranlib` 缺失

host QuickJS 归档时缺少：

```text
gcc-ar: not found
```

解决：指向系统 binutils：

```bash
ln -sf /usr/bin/ar     ~/.local/bin/gcc-ar
ln -sf /usr/bin/ranlib ~/.local/bin/gcc-ranlib
ln -sf /usr/bin/nm     ~/.local/bin/gcc-nm
```

### 2.4 1 Mbps 烧录在 usbipd 下超时

6.3 MB 镜像 @ 1 Mbps 在 86% 处超时。改用 **460800** 成功：

```bash
sftool -c SF32LB52 -p /dev/ttyUSB0 -b 460800 \
  --before default_reset --after soft_reset \
  write_flash nuttx.bin@0x12010000
```

### 2.5 打开串口会复位

CH340 的 RTS 直连复位。用 `pyserial`/串口工具打开端口会复位一次，必须等 `nsh>`
出现后再发命令。`serial_nsh.py` 已处理这个等待。

> 也可以使用板级 README 推荐的：
> `picocom -b 1000000 --noreset --lower-rts --lower-dtr /dev/ttyUSB0`

### 2.6 系统没有 `make`

本机未安装 `make`；openvela 的 **CMake + Ninja** 构建路径不依赖它。
请始终使用 `--cmake`（脚本已固定）。如果以后要用 make 构建：

```bash
sudo apt install build-essential
```

---

## 3. 可复现脚本

```bash
# 1. 安装 host 工具（git-lfs、Zig cc wrapper、binutils alias、LFS pull）
./openvela/setup-host-tools.sh

# 2. 构建 + 烧录 + 等待 NSH 自检
./openvela/build-flash.sh

# 3. 只读串口并执行命令
python3 openvela/serial_nsh.py --port /dev/ttyUSB0 \
  --commands "uname -a,free,ls /dev,ps"
```

`serial_nsh.py` 的 `--settle`（默认 3 s）用于等 LVGL/quickapp 日志安静下来，
`--delay`（默认 1.5 s）用于给 `i2c dev` 这类慢命令留输出时间。扫描 I2C 时建议：

```bash
python3 openvela/serial_nsh.py --settle 6 --delay 6 \
  --commands "i2c dev -b 1 0x29 0x30"
```

长命令（`ostest`、`hspi_demo 7200`）用定时捕获：

```bash
python3 openvela/capture_nsh.py --duration 300 \
  --output /tmp/ostest.log --command "ostest"
```

环境变量：

| 变量 | 默认 |
| --- | --- |
| `OPENVELA_WORKSPACE` | `$HOME/openvela` |
| `OPENVELA_PORT` | `/dev/ttyUSB0` |
| `OPENVELA_JOBS` | `8` |
| `OPENVELA_FLASH_BAUD` | `460800` |

### 3.1 版本锁定

`manifest-pinned.xml` 由以下命令生成，记录了本次验证时每个仓库的 commit：

```bash
cd ~/openvela
repo manifest -r -o ~/SiFli-Wiki/黄山派学习计划/openvela/manifest-pinned.xml
```

半年后复现时，先对照这个文件，不要直接假设 `dev-ai-contest-2026` 还是原来的代码。

---

## 4. 手动命令（与脚本等价）

```bash
cd ~/openvela
export PATH="$HOME/.local/bin:$PWD/prebuilts/cmake/linux-x86_64/bin:$PWD/prebuilts/build-tools/linux-x86_64/bin:$PATH"

./build.sh vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh --cmake -j8

cd cmake_out/lckfb_huangshan_pi_nsh
sftool -c SF32LB52 -p /dev/ttyUSB0 -b 460800 \
  --before default_reset --after soft_reset \
  write_flash nuttx.bin@0x12010000

python3 ~/SiFli-Wiki/黄山派学习计划/openvela/serial_nsh.py --port /dev/ttyUSB0
```

---

## 5. O1 外设自检进度

- [x] `ps` / `free` / `ls /dev` 基线记录
- [x] `fb` 显示测试：390×450、16 bpp、fblen 351000
- [x] `adc -n 1`：channel 5 = 3326
- [x] `date`：1970-01-01 00:00:11（RTC 在走，未校时）
- [x] `ostest`：300 秒完整跑完，`Exiting with status 0`，无 `nerrors`
- [ ] `buttons`：驱动加载，mask `0x01`（PA43_KEY2）；`hspi_demo` 直接读 PA43 仍为 0，首要嫌疑是未接电池/VBAT 未建立
- [x] `i2c dev`：去掉 `-z` 后确认 `0x29`、`0x30`、`0x49`、`0x6A` 四个地址
- [x] `lsm6dsl_reader`：连续输出加速度/陀螺仪/温度
- [ ] `lvgldemo widgets`：与默认 `vapp` 冲突（LVGL already initialized），需 `CONFIG_QUICKAPP_VAPP=n` 变体
- [x] 写一个最小 NSH 应用：`hspi_demo`（ADC + buttons + mqueue）

> 完整记录：`../progress/2026-11-29-OpenVela-O1外设自检.md`；逐项证据与下一步：
> `peripheral-check.md`。

### 5.1 两个已定位的问题

**按键**：板级 README 写 KEY1/KEY2，但驱动只注册 **KEY2（PA43）**；KEY1（PA34）是
`PWRKEY`，`bsp_pinmux.c` 中该脚配置被注释，驱动未注册。KEY2 电路是
`VBAT → SW2 → 5.1Ω → PA43`，15 kΩ 下拉，按下读到 1；**VBAT 没电时按下也读不到高电平**。
先确认按的是 KEY2、VBAT 有电、按住 1–2 秒。

**I2C**：`/dev/i2c0` = 硬件 I2C1（触摸 PA37/PA33），`/dev/i2c1` = 硬件 I2C2
（传感器 PA40/PA39 + 充电 IC 0x49）。触摸不在 bus 1；板级 README 的
`i2c dev 0x40 0x4f` 没写 `-b 1`，默认走 bus 0。

实测（**不加 `-z`**）：

```text
i2c dev -b 1 0x29 0x30   # 0x29 LTR-303, 0x30 MMC5603NJ
i2c dev -b 1 0x49 0x49   # 0x49 AW32001
i2c dev -b 1 0x6a 0x6a   # 0x6A LSM6DS3
lsm6dsl_reader           # 连续加速度/陀螺仪/温度
```

注意：用户态 `i2c get` 在该总线上会返回 `00` 或 `Transfer failed`，
但驱动启动时的 `WHO_AM_I` 检查和 `lsm6dsl_reader` 都正常。传感器数据以
`/dev/lsm6dsl0` 为准。

### 5.2 O2 起步：hspi_demo

源码在 `apps/hspi_demo/`（学习仓库），构建副本在
`/home/sf/openvela/apps/examples/hspi_demo`。

功能：

- 一个线程每 500 ms 读 `/dev/adc0`；
- 一个线程 poll `/dev/buttons`，并直接读 PA34/PA43 原始电平；
- 用 POSIX 消息队列把样本送到打印任务；
- 注册为 NSH 命令 `hspi_demo [seconds]`。

实测：

```text
nsh> hspi_demo 10
hspi_demo: start, 10 seconds
[btn] state=0x00000000
[raw] PA34=0
[raw] PA43=0
[adc] channel=5 value=3325
...
hspi_demo: done
```

- ADC 连续输出正常；
- 按键原始电平在按 KEY2/KEY1 时仍为 0，指向 VBAT/电池问题；
- 构建后镜像 Flash 6,513,984 B（38.83%），SRAM 219,200 B（41.81%）。

同步/构建：

```bash
./openvela/apps/sync-hspi-demo.sh
cd /home/sf/openvela
./build.sh vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh --cmake -j8
```

> 注意：`hspi_demo` 目前是**最小 MVP**，2 小时稳定性还没跑；下一步接电池复测按键，
> 再做 2 小时 `ps`/`free` 对比。

> 备注：本次 `uname -a` 显示 `arm nsh`，不是板级 README 示例里的
> `arm lckfb_huangshan_pi`；这是配置/版本字符串差异，设备节点、8 MB PSRAM、
> 390×450 framebuffer 已证明板级适配正常。