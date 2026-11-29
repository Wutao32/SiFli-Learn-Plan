---
permalink: openvela/apps/hspi-demo
---

# hspi_demo

> 最小 NuttX 应用：ADC + 按键 + POSIX 消息队列 + NSH 命令。  
> 目标：跨过 O2 的“自己写应用”门槛，同时用直接 GPIO 读来定位按键问题。

---

## 1. 功能

- `adc_thread`：每 500 ms 读 `/dev/adc0`，通过消息队列发送；
- `button_thread`：poll `/dev/buttons`，并直接读 PA34（KEY1/PWRKEY）和 PA43（KEY2）原始电平；
- `main`：从消息队列收样本并打印；
- 注册为 NSH 命令 `hspi_demo [seconds]`，默认 30 秒。

代码：`hspi_demo_main.c`。

---

## 2. 构建

```bash
cd "/home/sf/SiFli-Wiki/黄山派学习计划"
./openvela/apps/sync-hspi-demo.sh

cd /home/sf/openvela
./build.sh vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh --cmake -j8
```

首次新增应用要删掉 `cmake_out/lckfb_huangshan_pi_nsh` 重新配置，否则 Kconfig 可能看不到
`CONFIG_EXAMPLES_HSPI_DEMO`。

烧录：

```bash
cd cmake_out/lckfb_huangshan_pi_nsh
sftool -c SF32LB52 -p /dev/ttyUSB0 -b 460800 \
  --before default_reset --after soft_reset \
  write_flash nuttx.bin@0x12010000
```

---

## 3. 实测输出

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

- ADC channel 5 是内部 VBAT 通道，值约 3325 mV；
- `/dev/buttons` 初始 state 0；
- 用户按住 KEY2 2 秒、并单独按 KEY1，PA34/PA43 原始电平仍为 0。

结论：**ADC + 消息队列 + 线程 + NSH 注册都通了**；按键不是 upper-half 没上报，
而是 GPIO 原始电平没变化，首要嫌疑是未接电池/VBAT 未建立。

---

## 4. 下一步

1. 接 450 mAh 以上锂电池，复测 `[raw] PA43=1`；
2. 若接电池仍为 0，查实物板 V1.0 与 V1.2 原理图按键网络差异；
3. 跑 `hspi_demo 7200` 做 2 小时稳定性，前后对比 `free`/`ps`；
4. 把 `hspi_demo` 扩展成 O3 表盘的数据源（RTC/ADC/传感器）。

---

## 5. 注意

- 不提交 `/home/sf/openvela/apps/examples/hspi_demo` 到 openvela 公共仓；
- 板级 `defconfig` 的 `CONFIG_EXAMPLES_HSPI_DEMO_*` 是本地修改，`repo sync` 后重跑同步脚本；
- `sifli_gpio_read()` 是板级 vendor 符号，app 里用 `extern` 声明；如果上游改符号，需要同步调整。
