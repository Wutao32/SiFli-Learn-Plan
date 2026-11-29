# File: src/bsp_power.c

# src/bsp_power.c

## Overview

`bsp_power.c` defines `BSP_GPIO_Set`, `BSP_PowerDownCustom`, `BSP_PowerUpCustom` and 5 more.

It imports `src/bsp_board.h`. It belongs to the Application layer and is an entry point into it.

## Public API

- `BSP_GPIO_Set(int pin, int val, int is_porta) -> void`
- `BSP_PowerDownCustom(int coreid, bool is_deep_sleep) -> __WEAK`
- `BSP_PowerUpCustom(bool is_deep_sleep) -> __WEAK`
- `BSP_Power_Up(bool is_deep_sleep) -> void`
- `MPI2_POWER_PIN`
- `BSP_IO_Power_Down(int coreid, bool is_deep_sleep) -> void`
- `BSP_SDIO_Power_Up(void) -> void`
- `BSP_SDIO_Power_Down(void) -> void`

## Depends on

- `src/bsp_board.h`
