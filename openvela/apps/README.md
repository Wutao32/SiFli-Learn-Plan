---
permalink: openvela/apps/readme
---

# OpenVela 应用

> 源码放在学习仓库，构建时同步到 `/home/sf/openvela/apps/examples/`。  
> 这样学习仓库保留完整代码和复盘，openvela 工作区只做构建副本。

---

## 1. 当前应用

| 应用 | 状态 | 作用 |
| --- | --- | --- |
| [`hspi_demo`](hspi_demo/README.md) | MVP 已跑通 | ADC + 按键 + POSIX 消息队列 + NSH 命令 |

---

## 2. 同步到 openvela

```bash
./openvela/apps/sync-hspi-demo.sh
```

脚本会：

1. 把 `hspi_demo/` 复制到 `/home/sf/openvela/apps/examples/hspi_demo/`；
2. 在板级 `defconfig` 中补：

   ```text
   CONFIG_EXAMPLES_HSPI_DEMO=y
   CONFIG_EXAMPLES_HSPI_DEMO_PROGNAME="hspi_demo"
   CONFIG_EXAMPLES_HSPI_DEMO_PRIORITY=100
   CONFIG_EXAMPLES_HSPI_DEMO_STACKSIZE=4096
   ```

3. 不自动构建/烧录，避免误覆盖板子。

构建：

```bash
cd /home/sf/openvela
./build.sh vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/configs/nsh --cmake -j8
```

> 新增 app 后第一次要删除 `cmake_out/lckfb_huangshan_pi_nsh` 重新配置，否则 Kconfig
> 可能看不到新符号。

烧录：

```bash
cd cmake_out/lckfb_huangshan_pi_nsh
sftool -c SF32LB52 -p /dev/ttyUSB0 -b 460800 \
  --before default_reset --after soft_reset \
  write_flash nuttx.bin@0x12010000
```

---

## 3. 运行

```text
nsh> hspi_demo 10
```

参数是运行秒数，默认 30 秒。

---

## 4. 注意

- 这是对 `apps` 仓库的**本地修改**，不提交到 openvela 公共仓；
- 板级 `defconfig` 也是本地修改，`repo sync` 后重新运行同步脚本；
- 2 小时稳定性还没跑；当前只验证了 10 秒和 120 秒运行。
