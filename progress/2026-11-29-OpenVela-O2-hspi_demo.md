---
permalink: progress/2026-11-29-open-vela-o2-hspi-demo
---

# 2026-11-29｜OpenVela O2 起步：hspi_demo

## 目标

跨过“自己写 NuttX 应用”的门槛：

- 从 NSH 启动一个自建命令；
- 用 POSIX 线程读 `/dev/adc0` 和 `/dev/buttons`；
- 用 POSIX 消息队列把样本传给打印任务；
- 同时用直接 GPIO 读 PA34/PA43，区分“按键驱动问题”和“GPIO/VBAT 问题”。

## 实现

源码：`openvela/apps/hspi_demo/`

| 文件 | 作用 |
| --- | --- |
| `hspi_demo_main.c` | ADC 线程、按键线程、消息队列、打印任务 |
| `Kconfig` | `CONFIG_EXAMPLES_HSPI_DEMO` |
| `CMakeLists.txt` | `nuttx_add_application` |
| `Make.defs` / `Makefile` | make 构建兼容 |

同步脚本：`openvela/apps/sync-hspi-demo.sh`

它把 app 复制到 `/home/sf/openvela/apps/examples/hspi_demo`，并在板级 `defconfig` 补：

```text
CONFIG_EXAMPLES_HSPI_DEMO=y
CONFIG_EXAMPLES_HSPI_DEMO_PROGNAME="hspi_demo"
CONFIG_EXAMPLES_HSPI_DEMO_PRIORITY=100
CONFIG_EXAMPLES_HSPI_DEMO_STACKSIZE=4096
```

## 构建与烧录

```bash
./openvela/apps/sync-hspi-demo.sh
cd /home/sf/openvela
./build.sh vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh --cmake -j8
cd cmake_out/lckfb_huangshan_pi_nsh
sftool -c SF32LB52 -p /dev/ttyUSB0 -b 460800 \
  --before default_reset --after soft_reset \
  write_flash nuttx.bin@0x12010000
```

构建结果：

```text
flash: 6,513,984 B / 16 MB (38.83%)
sram:    219,200 B / 512 KB (41.81%)
```

## 运行结果

```text
nsh> hspi_demo 10
hspi_demo: start, 10 seconds
[btn] state=0x00000000
[raw] PA34=0
[raw] PA43=0
[adc] channel=5 value=3325
[adc] channel=5 value=3325
...
hspi_demo: done
```

- ADC 每 500 ms 输出一次，channel 5（内部 VBAT）约 3325 mV；
- `/dev/buttons` 初始 state 0；
- 用户按住 KEY2 2 秒、并单独按 KEY1，PA34/PA43 原始电平仍为 0。

运行退出后：

```text
nsh> free
     total       used       free    maxused    maxfree  nused  nfree name
   8677600     911792    7765808     912152    7686576   1114      2 Umem

nsh> ps
  ... nsh_main
  ... vapp hap://app/com.application.lyra.demo
```

`hspi_demo` 的线程/消息队列已清理，`ps` 中没有残留任务；但这不是 2 小时稳定性证据。

## 结论

- ✅ 自建 NSH 应用、线程、消息队列、ADC、GPIO 原始读全部跑通；
- ✅ 证明按键问题不在 `buttons` upper-half：GPIO 原始电平就没变；
- ⚠️ 首要嫌疑是**未接电池 / VBAT 未建立**。立创硬件文档也提示“未接入电池的情况下可能长按不可用”。

## 下一步

1. 接 450 mAh 以上锂电池，复测 `[raw] PA43=1`；
2. 若接电池仍为 0，查实物板 V1.0 与 V1.2 原理图按键网络差异；
3. `hspi_demo 7200` 跑 2 小时，前后对比 `free`/`ps`；
4. 扩展为 O3 表盘数据源（RTC/ADC/传感器）。

## 产出

- `openvela/apps/hspi_demo/`
- `openvela/apps/sync-hspi-demo.sh`
- `openvela/capture_nsh.py`
- 串口日志：[`../openvela/logs/hspi_demo-120s.log`](../openvela/logs/hspi_demo-120s.log)
- 本文
