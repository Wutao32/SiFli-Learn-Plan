# How BSP_IO_Init works

# How BSP_IO_Init works

This operation starts in `BSP_IO_Init` (`src/bsp_init.c`). The 12 steps below are the calls that carry it, in the order the code makes them.

```mermaid
flowchart TD
  S1["<b>BSP_IO_Init</b><br/><small>bsp_init.c</small>"]
  S2["<b>BSP_PIN_Init</b><br/><small>bsp_pinmux.c</small>"]
  S3["<b>BSP_PIN_Common</b><br/><small>bsp_pinmux.c</small>"]
  S4["<b>board_pinmux_psram_func3</b><br/><small>bsp_pinmux.c</small>"]
  S5["<b>board_pinmux_psram_func1_2_4</b><br/><small>bsp_pinmux.c</small>"]
  S6["<b>board_pinmux_psram_func0</b><br/><small>bsp_pinmux.c</small>"]
  S7["<b>board_pinmux_mpi1_none</b><br/><small>bsp_pinmux.c</small>"]
  S8["<b>BSP_PIN_LCD</b><br/><small>bsp_pinmux.c</small>"]
  S9["<b>BSP_GPIO_Set</b><br/><small>bsp_power.c</small>"]
  S10["<b>BSP_PIN_Touch</b><br/><small>bsp_pinmux.c</small>"]
  S11["<b>BSP_Power_Up</b><br/><small>bsp_power.c</small>"]
  S12["<b>BSP_PowerUpCustom</b><br/><small>bsp_power.c</small>"]
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S3 --> S5
  S3 --> S6
  S3 --> S7
  S2 --> S8
  S8 --> S9
  S8 --> S10
  S1 --> S11
  S11 --> S12
  click S1 "?page=module_page%3Asrc" "Open the Src page"
  click S2 "?page=module_page%3Asrc" "Open the Src page"
  click S3 "?page=module_page%3Asrc" "Open the Src page"
  click S4 "?page=module_page%3Asrc" "Open the Src page"
  click S5 "?page=module_page%3Asrc" "Open the Src page"
  click S6 "?page=module_page%3Asrc" "Open the Src page"
  click S7 "?page=module_page%3Asrc" "Open the Src page"
  click S8 "?page=module_page%3Asrc" "Open the Src page"
  click S9 "?page=module_page%3Asrc" "Open the Src page"
  click S10 "?page=module_page%3Asrc" "Open the Src page"
  click S11 "?page=module_page%3Asrc" "Open the Src page"
  click S12 "?page=module_page%3Asrc" "Open the Src page"
```

## Steps

1. `BSP_IO_Init` `src/bsp_init.c:235-239` (Src)
2. `BSP_PIN_Init` `src/bsp_pinmux.c:277-283`, called by step 1 (Src)
3. `BSP_PIN_Common` `src/bsp_pinmux.c:100-211`, called by step 2 (Src)
4. `board_pinmux_psram_func3` `src/bsp_pinmux.c:71-87`, called by step 3 (conditional) (Src)
5. `board_pinmux_psram_func1_2_4` `src/bsp_pinmux.c:30-68`, called by step 3 (conditional) (Src)
6. `board_pinmux_psram_func0` `src/bsp_pinmux.c:11-27`, called by step 3 (conditional) (Src)
7. `board_pinmux_mpi1_none` `src/bsp_pinmux.c:89-97`, called by step 3 (Src)
8. `BSP_PIN_LCD` `src/bsp_pinmux.c:222-275`, called by step 2 (Src)
9. `BSP_GPIO_Set` `src/bsp_power.c:5-18`, called by step 8 (Src)
10. `BSP_PIN_Touch` `src/bsp_pinmux.c:213-220`, called by step 8 (Src)
11. `BSP_Power_Up` `src/bsp_power.c:84-100`, called by step 1 (Src)
12. `BSP_PowerUpCustom` `src/bsp_power.c:27-81`, called by step 11 (Src)



## Where these steps live

- **Src**

