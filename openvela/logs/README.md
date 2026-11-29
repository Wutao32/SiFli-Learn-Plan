---
permalink: openvela/logs/readme
---

# OpenVela 串口日志

| 文件 | 内容 | 来源 |
| --- | --- | --- |
| `ostest-300s.log` | `ostest` 300 秒完整输出，`Exiting with status 0` | `capture_nsh.py --duration 300 --command "ostest"` |
| `hspi_demo-120s.log` | `hspi_demo 120` 输出：ADC 连续采样、PA34/PA43 原始电平保持 0 | `capture_nsh.py --duration 120 --command "hspi_demo 120"` |
| `lvgldemo-conflict.log` | `lvgldemo widgets` 与 `vapp` 的 LVGL 初始化冲突 | `capture_nsh.py --duration 12 --command "lvgldemo widgets"` |

日志已去掉 ANSI 控制码，保留原始命令输出。  
生成脚本：`../capture_nsh.py`。