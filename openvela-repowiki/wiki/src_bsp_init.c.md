# File: src/bsp_init.c

# src/bsp_init.c

## Overview

`bsp_init.c` defines `FUNC_BSP_FLASH_DIV_GET`, `FUNC_BSP_FLASH_DIV_SET`, `rt_psram_init` and 10 more.

It imports `src/bsp_board.h`. It belongs to the Application layer and is an entry point into it.

## Public API

- `FUNC_BSP_FLASH_DIV_GET(i)`
- `rt_psram_init(void)`
- `rt_hw_flash_init(void)`
- `LXT_LP_CYCLE`
- `FUNC_BSP_FLASH_DIV_SET(i)`
- `rt_hw_flash1_init(uint8_t auto_detect)`
- `rt_hw_flash2_init(uint8_t auto_detect)`
- `BSP_GetOtpBase(void) -> uint32_t`
- `HXT_DELAY_EXP_VAL`
- `BSP_Board_PreInit(void) -> void`
- `BSP_PIN_Init(void)`
- `BSP_IO_Init(void) -> void`
- `SystemClock_Config(void) -> __WEAK`

## Depends on

- `src/bsp_board.h`
