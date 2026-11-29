# File: src/bsp_lcd_tp.c

# src/bsp_lcd_tp.c

## Overview

`bsp_lcd_tp.c` defines `BSP_PIN_LCD`, `BSP_LCD_Reset`, `BSP_LCD_PowerDown` and 8 more.

It imports `src/bsp_board.h`. It belongs to the Application layer and is an entry point into it.

## Public API

- `LCD_RESET_PIN`
- `TP_RESET`
- `LCD_VADD_EN`
- `BSP_PIN_LCD(void)`: LCD **********************************
- `BSP_LCD_Reset(uint8_t high1_low0) -> void`
- `BSP_LCD_PowerDown(void) -> void`
- `BSP_LCD_PowerUp(void) -> void`
- `BSP_PIN_Touch(void)`: Touch **********************************
- `BSP_TP_PowerUp(void) -> void`
- `BSP_TP_PowerDown(void) -> void`
- `BSP_TP_Reset(uint8_t high1_low0) -> void`

## Depends on

- `src/bsp_board.h`
