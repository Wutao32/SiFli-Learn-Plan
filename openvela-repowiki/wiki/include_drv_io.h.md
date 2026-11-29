# File: include/drv_io.h

# include/drv_io.h

## Overview

`drv_io.h` defines `HAL_MspInit`, `BSP_IO_Init`, `BSP_GetFlash1DIV` and 56 more. It is imported by `src/bsp_board.h` and `src/sifli_ap.c`.

It belongs to the API layer, and other layers import it.

## Public API

- `HAL_MspInit(void)`
- `BSP_IO_Init(void)`: @brief Init IO(pinmux) setting
- `BSP_GetFlash1DIV(void)`: @brief Get Flash divider
- `BSP_GetFlash2DIV(void)`
- `BSP_GetFlash3DIV(void)`
- `BSP_GetFlash4DIV(void)`
- `BSP_GetFlash5DIV(void)`
- `BSP_GetFlashExtDiv(void)`
- `BSP_SetFlash1DIV(uint16_t div)`: @brief Set Flash divider
- `BSP_SetFlash2DIV(uint16_t div)`
- `BSP_SetFlash3DIV(uint16_t div)`
- `BSP_SetFlash4DIV(uint16_t div)`
- `BSP_SetFlash5DIV(uint16_t div)`
- `BSP_SetFlashExtDiv(uint16_t div)`
- `BSP_IO_Power_Down(int coreid, bool is_deep_sleep)`: @brief Power up/down board
- `BSP_Power_Up(bool is_deep_sleep)`
- `BSP_PowerDownCustom(int coreid, bool is_deep_sleep)`
- `BSP_PowerUpCustom(bool is_deep_sleep)`
- `BSP_LCD_Reset(uint8_t high1_low0)`: @brief LCD power up/down/reset
- `BSP_LCD_PowerUp(void)`
- `BSP_LCD_PowerDown(void)`
- `BSP_TP_Reset(uint8_t high1_low0)`: @brief Touch power up/down/reset
- `BSP_TP_PowerUp(void)`
- `BSP_TP_PowerDown(void)`
- `BSP_Flash_get_handle(uint32_t addr)`: @brief Flash
- `BSP_Flash_get_handle_by_id(uint8_t id)`
- `BSP_Flash_read_id(uint32_t addr)`
- `BSP_Nor_read(uint32_t addr, uint8_t *buf, int size)`
- `BSP_Nor_erase(uint32_t addr, uint32_t size)`
- `BSP_Nor_write(uint32_t addr, const uint8_t *buf, uint32_t size)`
- `BSP_Flash_var_init(void)`
- `BSP_Flash_hw1_init(void)`
- `BSP_Flash_hw2_init(void)`
- `BSP_Flash_hw2_init_with_no_dtr(void)`
- `BSP_Flash_hw3_init(void)`
- `BSP_Flash_hw4_init(void)`
- `BSP_Flash_hw5_init(void)`
- `flash_get_freq(int clk_module, uint16_t clk_div, uint8_t hcpu)`
- `BSP_Flash_Init(void)`
- `BSP_SD_PowerUp(void)`: @brief SDIO
- `BSP_GPIO_Set(int pin, int val, int is_porta)`
- `bsp_psramc_init(void)`: @brief psram controller hardware initial.
- `bsp_psram_get_clk(uint32_t addr)`: @brief Get PSRAM clock frequency.
- `bsp_psram_update_refresh_rate(char *name, uint32_t value)`: @brief Update PSRAM refresh rate.
- `bsp_psram_enter_low_power(char *name)`: @brief PSRAM hardware enter low power.
- `bsp_psram_deep_power_down(char *name)`: @brief PSRAM hardware enter low power.
- `bsp_psram_exit_low_power(char *name)`: @brief PSRAM hardware exit from low power.
- `bsp_psram_set_pasr(char *name, uint8_t top, uint8_t deno)`: @brief PSRAM set partial array self-refresh.
- `bsp_psram_auto_calib(char *name, uint8_t *sck, uint8_t *dqs)`: @brief PSRAM auto calibrate delay.
- `bsp_psram_wait_idle(char *name)`: @brief Wait psram hardware idle.
- `bsp_psramc_init()`
- `bsp_psram_get_clk()`
- `bsp_psram_update_refresh_rate(name, value)`
- `bsp_psram_enter_low_power(name)`
- `bsp_psram_deep_power_down(name)`
- `bsp_psram_exit_low_power(name)`
- `bsp_psram_set_pasr(name, top, deno)`
- `bsp_psram_auto_calib(name, sck, dqs)`
- `bsp_psram_wait_idle(name)`

Also defined: `__DRV_IO_H__`.

## Used by

- `src/bsp_board.h`, `src/sifli_ap.c`
