---
permalink: openvela-repowiki/wiki/readme
---

# Repowise Wiki 导出页

> 由 Repowise 0.62.0 从板级 BSP 结构生成，`--no-prose`，共 32 页。  
> 索引 commit：`9c079cac3a5cce2c392318c641fd6602711eb3fb`  
> 生成时间：2026-11-29  
> 这些页面讲“有什么、怎么连”，不讲设计原因；设计原因看源码注释/commit/学习文档。

---

## 总览与上手

- [lckfb_huangshan_pi.md](lckfb_huangshan_pi.md) — 仓库总览、系统图、执行流、健康信号
- [onboarding_getting_started.md](onboarding_getting_started.md) — 上手路径
- [onboarding_how_it_works.md](onboarding_how_it_works.md) — 执行流与阅读顺序

## 模块

- [src.md](src.md) — `src/` 模块
- [include.md](include.md) — `include/` 模块

## 板级核心文件

- [src_sifli_ap.c.md](src_sifli_ap.c.md) — bring-up / 设备注册 / board_* 钩子
- [src_bsp_init.c.md](src_bsp_init.c.md) — PSRAM / Flash / 时钟 / BSP_IO_Init
- [src_bsp_pinmux.c.md](src_bsp_pinmux.c.md) — 引脚复用
- [src_bsp_lcd_tp.c.md](src_bsp_lcd_tp.c.md) — LCD / 触摸电源与复位
- [src_bsp_power.c.md](src_bsp_power.c.md) — 电源 / 充电 / SDIO
- [src_sf32lb52_buttons.c.md](src_sf32lb52_buttons.c.md) — KEY2 按键
- [src_sifli_gpio.c.md](src_sifli_gpio.c.md) — GPIO 字符设备

## 头文件与基础设施

- [include_board.h.md](include_board.h.md)
- [include_drv_io.h.md](include_drv_io.h.md)
- [include_nsh_romfsimg.h.md](include_nsh_romfsimg.h.md)
- [src_board.h.md](src_board.h.md)
- [src_bsp_board.h.md](src_bsp_board.h.md)
- [src_lckfb_huangshan_pi.h.md](src_lckfb_huangshan_pi.h.md)
- [src_Makefile.md](src_Makefile.md)

## 符号页

- [src_sifli_ap.c__sf32lb52_lchspi_ulp_bringup.md](src_sifli_ap.c__sf32lb52_lchspi_ulp_bringup.md)
- [src_bsp_init.c__BSP_IO_Init.md](src_bsp_init.c__BSP_IO_Init.md)
- [src_bsp_init.c__FUNC_BSP_FLASH_DIV_GET.md](src_bsp_init.c__FUNC_BSP_FLASH_DIV_GET.md)
- [src_bsp_pinmux.c__BSP_PIN_Init.md](src_bsp_pinmux.c__BSP_PIN_Init.md)
- [src_bsp_pinmux.c__BSP_PIN_LCD.md](src_bsp_pinmux.c__BSP_PIN_LCD.md)
- [src_bsp_pinmux.c__BSP_PIN_Touch.md](src_bsp_pinmux.c__BSP_PIN_Touch.md)
- [src_bsp_power.c__BSP_GPIO_Set.md](src_bsp_power.c__BSP_GPIO_Set.md)
- [src_bsp_power.c__BSP_PowerUpCustom.md](src_bsp_power.c__BSP_PowerUpCustom.md)
- [src_bsp_power.c__BSP_Power_Up.md](src_bsp_power.c__BSP_Power_Up.md)
- [src_sf32lb52_buttons.c__sf32lb52_button_initialize.md](src_sf32lb52_buttons.c__sf32lb52_button_initialize.md)
- [src_sifli_gpio.c__sifli_gpio_initialize.md](src_sifli_gpio.c__sifli_gpio_initialize.md)

## QuickApp 示例

- [src_etc_data_app_com.application.lyra.demo_app.js.md](src_etc_data_app_com.application.lyra.demo_app.js.md)
- [src_etc_data_app_com.calculator.vela_app.js.md](src_etc_data_app_com.calculator.vela_app.js.md)