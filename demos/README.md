# Demo 工程

这里存放学习过程中实际编译、烧录并验证过的工程。

| 工程 | 用途 | 状态 |
| --- | --- | --- |
| `hello_world/` | 第一个工程：编译、烧录、串口日志闭环 | ✅ 2026-11-29 实测通过 |

## 快速命令（黄山派）

```bash
cd hello_world/project
scons --board=sf32lb52-lchspi-ulp -j8
build_sf32lb52-lchspi-ulp_hcpu/uart_download.sh
```

Windows 下使用 `build_sf32lb52-lchspi-ulp_hcpu\uart_download.bat`，按提示输入 COM 号。

> 编译产物 `build_*` 与 SCons 的 `.sconsign.dblite` 已在 `.gitignore` 中忽略；仓库只保留源码、配置和验证记录。
