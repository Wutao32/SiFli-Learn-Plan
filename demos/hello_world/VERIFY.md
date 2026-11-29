# Hello World 烧录验证记录

## 结论

✅ 编译、烧录、串口启动日志全部通过。板子复位后运行新固件，串口输出 `Hello world!`，并进入 RT-Thread `msh />` 命令行。

## 环境

| 项目 | 值 |
| --- | --- |
| 日期 | 2026-11-29 |
| 板卡 | 立创·黄山派（SF32LB52-MOD-1-N16R8） |
| 板级名称 | `sf32lb52-lchspi-ulp` |
| SDK | `/home/sf/SiFli-SDK/main`（SiFli-SDK 2.5.0） |
| 编译主机 | WSL2 / Linux |
| 烧录主机 | Windows（CH340 在 `COM7`） |
| 烧录工具 | `sftool 0.1.16`（Windows） |
| 串口 | `COM7`，`1,000,000` baud，8N1 |

## 编译

```bash
cd demos/hello_world/project
. /home/sf/SiFli-SDK/main/export.sh
scons --board=sf32lb52-lchspi-ulp -j8
```

结果：

```text
scons: done building targets.
Binary size: 300,880 B
ROM: 327,162 B / 8,388,608 B
RAM:  56,616 B /   523,264 B
```

生成的主要文件：

```text
build_sf32lb52-lchspi-ulp_hcpu/
├── bootloader/bootloader.bin   # @0x12010000
├── main.bin                   # @0x12020000
├── ftab/ftab.bin              # @0x12000000
├── main.elf
├── main.map
├── uart_download.sh
└── uart_download.bat
```

## 烧录

### 方式 A：Windows 侧（COM7）

```powershell
sftool.exe -p COM7 -c SF32LB52 -m nor write_flash `
  "bootloader.bin@0x12010000" `
  "main.bin@0x12020000" `
  "ftab.bin@0x12000000"
```

> 也可以直接运行 `build_sf32lb52-lchspi-ulp_hcpu\uart_download.bat`，输入 `7`（对应 COM7）。

### 方式 B：WSL + usbipd 直通（推荐）

Windows PowerShell（设备已 `Shared` 时可跳过 `bind`）：

```powershell
usbipd list
usbipd bind --busid 1-9      # 仅首次需要，管理员权限
usbipd attach --wsl --busid 1-9
```

WSL 侧确认：

```bash
ls -l /dev/ttyUSB0
dmesg | tail -20
```

烧录（实测 1 Mbps 在 usbipd 下会超时，460800 稳定）：

```bash
cd build_sf32lb52-lchspi-ulp_hcpu
sftool -p /dev/ttyUSB0 -c SF32LB52 -m nor -b 460800 \
  write_flash "bootloader/bootloader.bin@0x12010000" \
              "main.bin@0x12020000" \
              "ftab/ftab.bin@0x12000000"
```

烧录完成后，WSL 侧用 RTS 复位并读取日志：

```python
import serial, time
s = serial.Serial('/dev/ttyUSB0', 1000000, timeout=1)
s.setRTS(True); time.sleep(0.15); s.setRTS(False)
time.sleep(2.5)
print(s.read(16384).decode('utf-8', 'replace'))
s.close()
```

> 用完想还给 Windows：在 PowerShell 执行 `usbipd detach --busid 1-9`。

## 串口验证

烧录完成后用 RTS 复位，串口输出：

```text
SFBL
Serial:c2,Chip:4,Package:3,Rev:3  Reason:00000000

 \ | /
- SiFli Corporation
 / | \     build on Nov 29 2026, 2.5.0 build 121aa105
 2020 - 2022 Copyright by SiFli team
aw32001_init ok,  time consum: 0.00 ms.
mount /dev sucess
[I/drv.rtc] PSCLR=0x80000100 DivAI=128 DivAF=0 B=256
[I/drv.rtc] RTC use LXT RTC_CR=00000001
[I/drv.rtc] Init RTC, wake = 0
[I/drv.audprc] init 00 ADC_PATH_CFG0 0x606
[I/drv.audprc] HAL_AUDPRC_Init res 0
[I/drv.audcodec] HAL_AUDCODEC_Init res 0
[I/TOUCH] Regist touch screen driver, probe=12033dd9
call par CFG1(3313)
fc 9, xtal 2000, pll 2094
call par CFG1(3313)
fc 7, xtal 2000, pll 1678
[I/FAL] Flash Abstraction Layer (V0.5.99) initialize success.
[I/FAL] The FAL MTD NOR device (dfu) created successfully
[I/FAL] The FAL MTD NOR device (ble) created successfully
Hello world!
msh />
```

## 现象解释

- `SFBL`：二级 bootloader 启动。
- `SiFli Corporation ... 2.5.0`：SDK 版本与构建时间。
- `mount /dev sucess`：文件系统/设备挂载。
- RTC / AUDIO / TOUCH / FAL 初始化：板级外设驱动加载。
- `Hello world!`：应用 `main()` 打印成功。
- `msh />`：RT-Thread FinSH 命令行就绪。

## 备注

- 如果串口没有输出：确认 BOOT 开关处于正常启动模式、波特率为 `1000000`、RTS 复位有效。
- 如果 `sftool` 连接失败：确认 CH340 的 COM 号、是否被串口助手占用、BOOT 是否处于下载模式。
- Windows 下打开串口若导致板子关机，请在设备管理器中禁用 modem 流控。
