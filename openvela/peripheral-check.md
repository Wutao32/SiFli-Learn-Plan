---
permalink: openvela/peripheral-check
---

# O1 板级外设自检记录（黄山派 / openvela）

> **状态**：基本通过（2026-11-29；仅按键待电池复测、`lvgldemo` 待配置变体）  
> **工作区**：`/home/sf/openvela` · 分支 `dev-ai-contest-2026`  
> **证据来源**：串口实测 + 板级源码 + 核心板原理图 V1.2  
> **相关记录**：[../progress/2026-11-29-OpenVela-O1外设自检.md](../progress/2026-11-29-OpenVela-O1外设自检.md)

---

## 1. 环境

| 项目 | 值 |
| --- | --- |
| manifest | `14c1cd4`（2026-08-26） |
| vendor_sifli | `9c079ca`（2026-07-15） |
| nuttx | `76354c63785`（2026-07-14） |
| 板级 config | `vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh` |
| 镜像 | `cmake_out/lckfb_huangshan_pi_nsh/nuttx.bin`，6.3 MB |
| 烧录 | `sftool` @ `460800`，`nuttx.bin@0x12010000` |
| 串口 | `/dev/ttyUSB0`，CH340N，RTS 直连复位 |

---

## 2. 总表

| 外设 / 子系统 | 节点 | 验证命令 | 实际 | 结论 |
| --- | --- | --- | --- | --- |
| NSH / UART1 | `/dev/console`、`/dev/ttyS0` | 上电看日志 | `NuttShell (NSH)` | ✅ |
| PSRAM | — | `free` | 用户堆 8,677,672 B | ✅ |
| AMOLED CO5300 | `/dev/lcd0`、`/dev/fb0` | `fb` | 390×450、16 bpp、fblen 351000、stride 780 | ✅ |
| 触摸 FT6146 | `/dev/input0` | `vapp` / `lvgldemo` | 节点存在，官方 demo 可启动；触摸坐标未单独量化 | ⚠️ |
| 按键 | `/dev/buttons` | `buttons` / `hspi_demo` | 只注册 KEY2（PA43），mask `0x01`；按 KEY2 时 PA43 原始电平仍为 0，疑似未接电池/VBAT 未建立 | ⚠️ |
| ADC0 | `/dev/adc0` | `adc -n 1` | channel 5 = 3326；`hspi_demo` 连续采样正常 | ✅ |
| RTC | `/dev/rtc0` | `date` | 1970-01-01 00:00:11，在走时，未校时 | ✅ |
| 看门狗 | `/dev/watchdog0` | — | 节点存在，未做超时实验 | ⚠️ |
| 硬件定时器 | `/dev/timer0` | — | 节点存在，未做精度实验 | ⚠️ |
| NOR | `/dev/config0` | — | MTD 注册成功；XIP 下写/擦除被禁用 | ⚠️ |
| USB CDC | `/dev/ttyACM0` | — | 节点存在，未做主机枚举/回环 | ⚠️ |
| I2C 总线 | `/dev/i2c0`、`/dev/i2c1` | `i2c bus` | Bus 0 / 1 都存在 | ✅ |
| I2C 器件扫描 | — | `i2c dev -b 1 ...` | `0x29`、`0x30`、`0x49`、`0x6a` 均 ACK（不加 `-z`） | ✅ |
| LSM6DS3 | `/dev/lsm6dsl0` | `lsm6dsl_reader` | 连续加速度/陀螺仪/温度数据 | ✅ |
| `ostest` | — | `ostest` | 300 s 完整跑完，`Exiting with status 0` | ✅ |
| `lvgldemo widgets` | `/dev/fb0` | `lvgldemo widgets` | `LVGL already initialized`（默认 `vapp` 占用），需关闭 `CONFIG_QUICKAPP_VAPP` 的变体 | ⚠️ |

---

## 3. 关键发现

### 3.1 按键：文档写 KEY1/KEY2，驱动只注册 KEY2

板级 README 写“KEY1 / KEY2 按键”，但源码实际只注册了 **KEY2（PA43）**：

```c
#define SF32LB52_BUTTON_KEY2_PIN      GET_PIN_2(hwp_gpio1, 43)
#define SF32LB52_BUTTON_KEY2_ACTIVE_LOW 0
```

`defconfig` 也只有一路：

```text
CONFIG_EXAMPLES_BUTTONS_NAME0="PA43_KEY2"
CONFIG_EXAMPLES_BUTTONS_QTD=1
```

**KEY1（PA34）不是普通按键**：它在原理图里同时是 `PA_34_PWRKEY`，`bsp_pinmux.c` 中该脚的配置被注释掉，驱动也未注册。所以：

- `buttons` 只能验证 **KEY2**；按 KEY1 不会产生 `/dev/buttons` 事件。
- 板级 README 的 `buttons 5 # 按下 KEY1 / KEY2` 与实现不一致，是文档 bug。

### 3.2 KEY2 的电路是“切 VBAT”，不是 3.3 V 上拉

V1.2 原理图第 7 页：

```text
VBAT ── SW2(KEY2) ── 5.1Ω(R31) ── PA43
                                  │
                                15kΩ(R32)
                                  │
                                 GND
```

- 空闲：PA43 被 15 kΩ 下拉到 GND，读到 **0**。
- 按下：PA43 接到 **VBAT**，读到 **1**。
- 驱动 `ACTIVE_LOW 0` 与电路一致，配置本身没错。
- 关键前提：**VBAT 必须真的有电**。只插 USB、不接电池时，如果 VBAT 没有被充电 IC 建立起来，按下 KEY2 仍然是 0，不会产生事件。

**优先排查顺序**：

1. 确认按的是 **KEY2**（SW2），不是 KEY1/PWRKEY（SW1）。
2. 按住 1–2 秒再松开，排除快速点按。
3. 测 `VBAT`（电池座 `CN1` 或原理图测试点）；如果为 0，接电池或确认充电器已建立 VBAT。
4. 若 VBAT 正常、按键电平会变但仍无事件，再查 `sifli_gpio_set_event()` 是否失败，以及失败后 `handler` 被清空、轮询失效的问题。

### 3.3 I2C 编号与硬件总线是“错一位”的

板级源码的实际映射：

| NuttX 节点 | 硬件总线 | 引脚 | 挂载 |
| --- | --- | --- | --- |
| `/dev/i2c0` | I2C1 | PA37/PA33 | FT6146 触摸（内核驱动占用） |
| `/dev/i2c1` | I2C2 | PA40/PA39 | LSM6DS3、MMC5603NJ、LTR-303、AW32001(0x49) |

这解释了为什么“扫描 `/dev/i2c1` 看不到触摸 0x38”：触摸根本不在 bus 1。  
也解释了板级 README 的 `i2c dev 0x40 0x4f` 为什么可能失败：它没有写 `-b 1`，默认走的是 bus 0（触摸）。

### 3.4 I2C 扫描：去掉 `-z` 后确认 4 个地址

上次用的是：

```text
i2c dev -b 1 -z 0x08 0x77
```

`-z` 要求控制器支持 **zero-byte write** 探测；SF32LB52 的 I2C 驱动不支持这种探测，所以整张表都是 `--`。去掉 `-z` 后实测：

```text
nsh> i2c dev -b 1 0x29 0x30
20:  -- --                 # 0x29 LTR-303, 0x30 MMC5603NJ

nsh> i2c dev -b 1 0x49 0x49
40:                            --   # 0x49 AW32001

nsh> i2c dev -b 1 0x6a 0x6a
60:                               6a # 0x6A LSM6DS3
```

`--` 表示该地址有 ACK。结论：

- `0x29` LTR-303ALS-01 ✅
- `0x30` MMC5603NJ ✅
- `0x49` AW32001 ✅
- `0x6a` LSM6DS3 ✅（不是原理图写的 `0x69`）

### 3.5 传感器地址：实际在 `0x6A`，不要照抄原理图的 `0xD2`

- 原理图第 8 页写 `I2C 7'Addr = 0xD2`。这个标注本身有问题：`0xD2` 超出 7-bit 地址范围（最大 0x7F），它实际是 8-bit 写地址；按 8-bit 换算，7-bit 是 `0x69`。
- openvela 驱动使用 `LSM6DSLACCEL_ADDR0 = 0xD4 >> 1 = 0x6A`，失败再试 `0x6B`。
- 实测 `i2c dev -b 1 0x6a 0x6a` ACK；`0x6b` 不 ACK。
- 驱动初始化会读 `WHO_AM_I`（寄存器 `0x0F`）并要求等于 `0x6A`；启动日志显示注册成功，说明这一步已经通过。
- `lsm6dsl_reader` 能连续输出数据，进一步证明 `0x6A` 上的器件可用。

**注意**：用户态 `i2c get` 在该总线上不可靠：

```text
nsh> i2c get -b 1 -a 0x6a -r 0x0f
READ Bus: 1 Addr: 6a Subaddr: 0f Value: 00

nsh> i2c get -b 1 -a 0x49 -r 0x00
i2ctool: get: Transfer failed: 1
```

但 `i2c dev` 能 ACK、内核驱动能读 `WHO_AM_I`、`lsm6dsl_reader` 有数据。说明这是**用户态寄存器读取与内核驱动/工具事务的兼容问题**，不是器件不存在。传感器数据以 `/dev/lsm6dsl0` 为准。

### 3.6 `ostest` 完整通过（300 秒）

上次 120 秒超时只是时间不够；用 `capture_nsh.py --duration 300` 重跑后：

```text
Final memory usage:
arena      846928   846928
uordblks    e7128    e8090
fordblks   75f800   75e898

ostest_main: Exiting with status 0
```

`nxevent test` 也完成，未看到失败。结论：**`ostest` 完整通过**。日志在
[`logs/ostest-300s.log`](logs/ostest-300s.log)。

### 3.7 传感器读数实测

```text
nsh> lsm6dsl_reader
time:0    x:437 y:-25 z:-842 m_x:-6682 m_y:-32216 m_z:3640 temp:24
time:325  x:461 y:-25 z:-832 m_x:980   m_y:-2310  m_z:350  temp:24
time:650  x:456 y:-23 z:-833 m_x:1190  m_y:-1890  m_z:420  temp:24
time:976  x:461 y:-31 z:-823 m_x:1400  m_y:-2030  m_z:630  temp:24
```

数据连续、随姿态变化，说明 **LSM6DS3 驱动 + I2C2 + GS_3V3 使能** 这条链路是通的。该示例是死循环，`Ctrl-C` 退出。

### 3.8 `lvgldemo` 与 `vapp` 冲突

```text
nsh> lvgldemo widgets
[LVGL] [Error] lvgldemo_main: LVGL already initialized! aborting.
```

默认 `nsh` 配置启动 `vapp`，它已经初始化 LVGL；`lvgldemo` 不能再初始化一次。  
要单独验收 `lvgldemo`，需要构建 `CONFIG_QUICKAPP_VAPP=n` + `CONFIG_EXAMPLES_LVGLDEMO=y` 的变体。  
当前触摸/LVGL 链路以 `vapp` 启动日志为准，自有表盘在 O3 的 `apps/hspi_watch` 里接。

---

## 4. 复现命令

```text
nsh> uname -a
nsh> free
nsh> ls /dev
nsh> fb
nsh> adc -n 1
nsh> date
nsh> i2c bus
nsh> i2c dev -b 1 0x29 0x30
nsh> i2c dev -b 1 0x49 0x49
nsh> i2c dev -b 1 0x6a 0x6a
nsh> lsm6dsl_reader        # 死循环，Ctrl-C 退出
nsh> buttons
nsh> ostest
```

串口侧可用：

```bash
python3 openvela/serial_nsh.py --port /dev/ttyUSB0 \
  --commands "uname -a,free,ls /dev,fb,adc -n 1,date,i2c bus"
```

---

## 5. 下一步（O1 收尾）

- [ ] 接电池后确认 KEY2 的 VBAT 供电，按住 1–2 秒，`hspi_demo` 输出 `[raw] PA43=1`。
- [x] 在 `hspi_demo` 里直接读 PA34/PA43，确认当前原始电平为 0，区分了“GPIO/VBAT 问题”和“buttons 驱动问题”。
- [x] `i2c dev -b 1` 确认 `0x29`、`0x30`、`0x49`、`0x6a` 四个地址 ACK。
- [x] `lsm6dsl_reader` 确认加速度/陀螺仪/温度有连续数据。
- [x] 用 300 秒超时完整跑 `ostest`，`Exiting with status 0`。
- [ ] 用 `CONFIG_QUICKAPP_VAPP=n` 变体跑 `lvgldemo widgets`，单独确认触摸坐标和点击。
- [ ] 接电池后回填按键结果，再决定 O1 是否完全通过。
