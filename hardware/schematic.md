---
permalink: hardware/schematic
---

# 黄山派核心板原理图 V1.2（页索引）

> 文件：`资料/SCH_黄山派核心板_SCH_V1.2_2026-11-29.pdf`  
> 页数：9 页 · 更新日期 2025-06-26 · 创建日期 2025-06-09  
> 标题栏：`黄山派核心板_SCH_V1.2`，VER 标注 `V1.0`，A3/A4 混排  
> 说明：本页索引由 PDF 文本 + 页面渲染整理；第 9 页为超长机械/装配图，未放入网页缩略图。

---

## 页面索引

| 页 | 标题 | 关键内容 | 图片 |
| --- | --- | --- | --- |
| 1 | SF32LB52-MOD-1 核心板总图 | 模组 U1 引脚、功耗测试点、LP5240 电源开关、USB 22Ω 串阻 | [page-01.png](schematic/page-01.png) |
| 2 | POWER / OVP & Charger & 电池 | OVP LP5305AQVF、Charger AW32001ECSR、VSYS_1/VCC_3V3 LDO、电池 CN1 | [page-02.png](schematic/page-02.png) |
| 3 | DEBUG | USB-C、CH340N、CH_3V3 LDO、PA44 VBUS_DET | [page-03.png](schematic/page-03.png) |
| 4 | LCM_QSPI_Panel | 22p FPC、QSPI AMOLED、FT6146 触摸、串阻/测试点 | [page-04.png](schematic/page-04.png) |
| 5 | MicroSD Card | TF-115Y-ACP9、SPI1、卡检测 | [page-05.png](schematic/page-05.png) |
| 6 | AUDIO | NS4150B Class-D PA、LMA2718T421-OA5 MEMS MIC、喇叭 CN2、PA42 | [page-06.png](schematic/page-06.png) |
| 7 | GPIO / KEY / RGB / 30p | KEY1/KEY2、WS2812B-2020、马达、30p CN3、电源跳线 | [page-07.png](schematic/page-07.png) |
| 8 | Sensor | LSM6DS3TR-C、MMC5603NJ、LTR-303ALS-01、GS_3V3、上拉 | [page-08.png](schematic/page-08.png) |
| 9 | 机械/装配长图 | 文本为空，PDF 中为超长图 | 见 PDF 第 9 页 |

---

## 关键核对结果

### 电源 / 充电（第 2 页）

- **OVP**：`U17 LP5305AQVF`，标注兼容 `SY5320-DBFRS`。
- **Charger**：`U3 AW32001ECSR`，标注“请勿更新 PCB 封装”，兼容 `MP2662 / ETA4662 / SGM41562 / AW32001E / SY6105`。
  - 结论：**V1.2 核心板实际是 AW32001ECSR**；板卡指南里写的 SY6103 与 V1.2 原理图不一致。
  - openvela 板级 README 记录 AW32001 在 `0x49`；最终以实测 I2C 扫描为准。
- **VSYS → VSYS_1**：`U2 LP5240HVF`，使能受 `PA_38` 控制。
- **VSYS_1 → VCC_3V3**：`U4 ETA5055V330DS2F`，使能受 `PA_26` 控制。
- **电池座**：`CN1 A1257WR-S-2P`，`VBAT_S` / `VBAT`。
- **30p 跳线**：`VSYS_S` 与 `VSYS` 通过 30p 跳线帽连接；5-6 / 7-8 / 11-12 正常短接。

### 调试 / USB（第 3 页）

- USB-C：`USB1 KH-TYPE-C-16P`，CC 5.1k 下拉。
- USB-UART：`U5 CH340N`，`PA_19_UART_TXD` / `PA_18_UART_RXD`。
- `PA_44_VBUSDET` 用于充电器插入检测。
- CH340N 由 `U18 ETA5055V330DS2F` 生成 `CH_3V3`；电池供电时可关闭。

### 显示 / 触摸（第 4 页）

- 22p FPC：`FPC1 AFH34-S22FIA-1H`。
- QSPI：`PA_03 CS / PA_04 CLK / PA_05–08 D0–D3 / PA_02 TE / PA_00 RST / PA_01 BL_PWM`。
- 触摸 I2C1：`PA_37 SCL / PA_33 SDA / PA_41 INT / PA_09 RST`。
- 串阻 22Ω + 功耗测试点。

### 存储 / 音频（第 5–6 页）

- TF 卡：`CARD1 TF-115Y-ACP9`，SPI1 `PA_29 CS / PA_28 CLK / PA_24 DO / PA_25 DI / PA_27 CD`。
- 音频 PA：`U6 NS4150B` Class-D，`PA_42` 使能，喇叭 `CN2 A1257WR-S-2P`。
- MIC：`U9 LMA2718T421-OA5` MEMS MIC，`MIC_BIAS` / `ADCIN`。

### GPIO / 按键 / RGB（第 7 页）

- KEY1：`SW1 GT-TC191A-H026-L60` → `PA_34_KEY1`。
- KEY2：`SW2 GT-TC191A-H026-L60` → `PA_43_KEY2`。
- RGB LED：`LED3 WS2812B-2020` → `PA_32`。板卡指南写 SK6812MINI-HS，V1.2 原理图为 WS2812B-2020，均为单线 RGB LED，协议兼容性需按实际器件确认。
- 马达：`PA_20_VIB_PWM`。
- 30p：`CN3 XDZ127-2-15-S-1.0-G1`，含 VBAT/VSYS/VCC_3V3 跳线和 GPIO/UART/I2C/SPI/USB。

### 传感器（第 8 页）

| 器件 | 7-bit 地址 | 备注 |
| --- | --- | --- |
| LSM6DS3TR-C | `0x69` | 原理图标注 `0xD2`（8-bit）；INT1 → PA31 |
| MMC5603NJ | `0x30` | 磁力计 |
| LTR-303ALS-01 | `0x29` | 环境光 |
| GS_3V3 LDO | — | ETA5055，`PA_30` 使能；关闭传感器电源可降功耗 |

- I2C 上拉：R44/R45 2.2kΩ。
- `PA_30` 同时控制 GS_3V3；低功耗时可关闭。

---

## 模组规格书 V0.2 核对

文件：`资料/DS5203-SF32LB52-MOD-1技术规格书+V0p2.pdf`

- 45 页，V0.2，创建日期 2025-04-07。
- 模组：`SF32LB52-MOD-1-N16R8`，16MB QSPI-NOR + 8MB OPI-PSRAM，尺寸 27.9 × 18.0 × 3.1 mm。
- 68 pin；完整管脚 MUX 表在 PDF 第 9–13 页。
- 电源：VSYS 3.2–4.7V（锂电）或 3.7–4.7V（非锂电），IO 3.3V。
- **蓝牙版本差异**：V0.2 写“双模蓝牙 5.3”，当前 52x 选型表/板卡资料写“蓝牙 6.3”。这是文档版本差异，实际协议能力以最新芯片规格书/固件为准。

---

## 使用建议

1. 先看第 2 页确认电源/充电 IC 与跳线，再上电。
2. 看第 4 页确认 22p FPC 线序和触摸 I2C。
3. 看第 7 页确认 30p、按键、RGB、马达。
4. 看第 8 页确认传感器地址和 GS_3V3 使能。
5. 需要精确网络/器件参数时，打开 PDF 对应页或原始 `.epro`。