# 黄山派引脚表

> 从 `source/zh_CN/board/sf32lb52x/SF32LB52-黄山派.md` 自动解析。  
> 完整电气连接以官方原理图/PCB 为准。

## 模组引脚（68 pin）

| Pin | Signal | Function |
| --- | --- | --- |
| 1 | `GND` | 接地 |
| 2 | `PA_44` | VBUS_DET，充电器插入检测 |
| 3 | `PA_43` | KEY2 |
| 4 | `PA_42` | Audio_PA_EN |
| 5 | `PA_23` | XTAL32K_XO，默认NC |
| 6 | `PA_22` | XTAL32K_XI，默认NC |
| 7 | `PA_41` | 触摸屏中断INT |
| 8 | `PA_40` | 传感器I2C1_SCL |
| 9 | `PA_39` | 传感器I2C1_SDA |
| 10 | `PA_38` | VSYS to VSYS_1切换控制 |
| 11 | `PA_37` | 触摸屏I2C_SCL |
| 12 | `PA_36` | USB_DM |
| 13 | `PA_35` | USB_DP |
| 14 | `PA_34` | HOME和长按复位按键 |
| 15 | `PA_33` | 触摸屏I2C_SDA |
| 16 | `PA_32` | RGB LED |
| 17 | `VDD33_VOUT2` | 3.3V电源输出 |
| 18 | `PA_24` | SPI1_DIO，SD卡接口信号 |
| 19 | `PA_25` | SPI1_DI，SD卡接口信号 |
| 20 | `PA_26` | VSYS_1 to VCC33切换控制 |
| 21 | `PA_27` | SD卡_CD信号 |
| 22 | `PA_28` | SPI1_CLK，SD卡接口信号 |
| 23 | `PA_29` | SPI1_CS，SD卡接口信号 |
| 24 | `PA_30` | VSYS_1 to HR3V3切换控制 |
| 25 | `PA_31` | 传感器INT1 |
| 26 | `GND` | 接地 |
| 27 | `VBAT` | 3.7~4.7V电源输入 |
| 28 | `PA_20` | vibrator PWM |
| 29 | `PA_19` | DB_UART_TXD, 程序下载及软件调试接口 |
| 30 | `PA_18` | DB_UART_RXD, 程序下载及软件调试接口 |
| 31 | `PA_11` | Charger I2C0_SDA |
| 32 | `PA_10` | Charger I2C0_SCL |
| 33 | `AU_DAC1P_OUT` | 模拟音频输出信号 |
| 34 | `AU_DAC1N_OUT` | 模拟音频输出信号 |
| 35 | `GND` | 接地 |
| 36 | `MIC_BIAS` | MIC偏置电压 |
| 37 | `MIC_ADC_IN` | MIC输入信号 |
| 38 | `PA_09` | 触摸屏中断RST |
| 39 | `PA_08` | QSPI D3，LCD接口信号 |
| 40 | `PA_07` | QSPI D2，LCD接口信号 |
| 41 | `PA_06` | QSPI D1，E-Paper DC，LCD接口信号 |
| 42 | `PA_05` | QSPI D0，E-Paper SDI，LCD接口信号 |
| 43 | `PA_04` | QSPI CLK，E-Paper SCLK，LCD接口信号 |
| 44 | `PA_03` | QSPI CS，E-Paper CS，LCD接口信号 |
| 45 | `PA_02` | QSPI TE，E-Paper BUSY，LCD接口信号 |
| 46 | `PA_01` | BL PWM，LCD接口信号 |
| 47 | `PA_00` | RSTB，LCD接口信号 |
| 48 | `GND` | 接地 |
| 49 | `GND` | 接地 |
| 50 | `GND` | 接地 |
| 51 | `GND` | 接地 |
| 52 | `GND` | 接地 |
| 53 | `GND` | 接地 |
| 54 | `GND` | 接地 |
| 55 | `GND` | 接地 |
| 56 | `GND` | 接地 |
| 57 | `GND` | 接地 |
| 58 | `GND` | 接地 |
| 58 | `GND` | 接地 |
| 60 | `GND` | 接地 |
| 61 | `VBATS` | 电池电压检测输入 |
| 62 | `NC` | NC |
| 63 | `PA_15` | MPI2_D0，SD1_CMD |
| 64 | `PA_16` | MPI2_CLK，SD1_D0 |
| 65 | `PA_17` | MPI2_D3，SD1_D1 |
| 66 | `PA_14` | MPI2_D2，SD1_CLK |
| 67 | `PA_13` | MPI2_D1，SD1_D3 |
| 68 | `PA_12` | MPI2_CS，SD1_D2 |

## 30p 排针

| Pin | Signal | Function |
| --- | --- | --- |
| 1 | `USB_VBUS_5V` | USB TypeC VBUS |
| 2 | `USB_VBUS_5V` | USB TypeC VBUS |
| 3 | `GND` | 接地 |
| 4 | `GND` | 接地 |
| 5 | `VBAT_S` | VBAT电源输出，需和VBAT管脚短接 |
| 6 | `VBAT` | VBAT电源输入，需和VBAT_S管脚短接 |
| 7 | `VSYS_S` | VSYS电源输出，需和VSYS管脚短接 |
| 8 | `VSYS` | VSYS电源输入，需和VSYS_S管脚短接 |
| 9 | `GND` | 接地 |
| 10 | `GND` | 接地 |
| 11 | `VCC_3V3_S` | VCC_3V3电源输出，需和VCC_3V3管脚短接 |
| 12 | `VCC_3V3` | VCC_3V3电源输入，需和VCC_3V3_S管脚短接 |
| 13 | `PA_36` | Default USB_DM |
| 14 | `PB_39` | Default I2C1_SDA |
| 15 | `PA_35` | Default USB_DP |
| 16 | `PA_40` | Default I2C1_SCL |
| 17 | `PA_32` | Default RGN-LED data, 可以用做GPIO |
| 18 | `PA_30` | Default Sensor power control，当GPIO使用时，会影响PA39和PA40 |
| 19 | `PA_29` | Default SPI1_CS，可以用做GPIO，扩展时核心板上的TF卡不能插入 |
| 20 | `PA_24` | Default SPI1_DO，可以用做GPIO，扩展时核心板上的TF卡不能插入 |
| 21 | `PA_28` | Default SPI1_CLK，可以用做GPIO，扩展时核心板上的TF卡不能插入 |
| 22 | `PA_25` | Default SPI1_DI，可以用做GPIO，扩展时核心板上的TF卡不能插入 |
| 23 | `PA_27` | Default SD_DET，可以用做GPIO，扩展时核心板上的TF卡不能插入 |
| 24 | `PA_20` | Default VIB PWM，可以用做GPIO，扩展时核心板上的马达不能焊接 |
| 25 | `PA_19` | Debug UART_TXD |
| 26 | `PA_34` | KEY1，开关机和长按10s复位 |
| 27 | `PA_18` | Debug UART_RXD |
| 28 | `PA_43` | KEY2，功能按键 |
| 29 | `PA_11` | Default I2C0_SDA |
| 30 | `PA_10` | Default I2C0_SCL |

## 22p QSPI FPC

| Pin | Signal | Function |
| --- | --- | --- |
| 1 | `VBAT` | VBAT电源输出 |
| 2 | `PA_01` | BL_PWM信号（TFT屏时使用） |
| 3 | `PA_07` | QSPI D2，LCD接口信号 |
| 4 | `PA_08` | QSPI D3，LCD接口信号 |
| 5 | `NC` | NC |
| 6 | `NC` | NC |
| 7 | `NC` | NC |
| 8 | `NC` | NC |
| 9 | `NC` | NC |
| 10 | `NC` | NC |
| 11 | `PA_02` | QSPI TE，LCD接口信号 |
| 12 | `PA_00` | LCD Reset，LCD接口信号 |
| 13 | `PA_04` | QSPI CLK，SPI CLK，LCD接口信号 |
| 14 | `PB_05` | QSPI D0，SPI SDI，LCD接口信号 |
| 15 | `PA_03` | QSPI CS，SPI CS，LCD接口信号 |
| 16 | `PA_06` | QSPI D1，SPI DC，LCD接口信号 |
| 17 | `VDD_3V3` | 3.3V电源输出 |
| 18 | `PA_41` | 触摸屏INT中断信号 |
| 19 | `PA_33` | 触摸屏I2C_SDA信号 |
| 20 | `PA_37` | 触摸屏I2C_SCL信号 |
| 21 | `PA_09` | 触摸屏RTN复位信号 |
| 22 | `GND` | 接地 |

## 注意

- 模组 62–68 脚在 N16R8 上默认连接内部 NOR Flash，开发板不可用。
- TF 卡使用 PA24/25/27/28/29，与 30p 排针复用；插 TF 卡时不要把这些脚当普通 GPIO。
- 22p FPC 第 14 脚丝印为 PB05，与 PA05 是同一物理网络。
- 源文档中模组第 58 脚出现两次（均为 GND），此处保留原始行。
