# Src

# Src

`src`

**Language:** c | **Files:** 10 | **Public symbols:** 90 / 136


Covers the 10 source files in src. Does not cover code outside those directories, which is documented on its own pages.




## Overview

Src covers 10 c files across 1 directory, exposing 90 public symbols. It sits centrally in the import graph (mean PageRank 0.0342); draws on 2 internal modules.



## Files

Highest-PageRank first: the order to read them in.

- `src/bsp_board.h`: `bsp_board.h` defines `SystemClock_Config`, `HEAP_BEGIN`, `HEAP_BEGIN` and 4 more. It is imported by 5 files. All of them are in `src`. It imports `include/drv_io.h`. It belongs to the Application la

- `src/lckfb_huangshan_pi.h`: vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/lckfb_huangshan_pi.h Licensed to the Apache Software Foundation (ASF) under one or more contributor license agreements. See the NOTICE file distributed

- `src/sifli_gpio.c`: vendor/sifli/boards/sf32lb56x-hdk/src/sf32lb_gpio.c Licensed to the Apache Software Foundation (ASF) under one or more contributor license agreements. See the NOTICE file distributed with this work f

- `src/board.h`: `board.h` imports `src/bsp_board.h`. It belongs to the Application layer and is an entry point into it.

- `src/bsp_init.c`: `bsp_init.c` defines `FUNC_BSP_FLASH_DIV_GET`, `FUNC_BSP_FLASH_DIV_SET`, `rt_psram_init` and 10 more. It imports `src/bsp_board.h`. It belongs to the Application layer and is an entry point into it.

- `src/bsp_lcd_tp.c`: `bsp_lcd_tp.c` defines `BSP_PIN_LCD`, `BSP_LCD_Reset`, `BSP_LCD_PowerDown` and 8 more. It imports `src/bsp_board.h`. It belongs to the Application layer and is an entry point into it.

- `src/bsp_pinmux.c`: `bsp_pinmux.c` defines `BSP_PIN_Touch`, `BSP_PIN_LCD` and `BSP_PIN_Init`. It imports `src/bsp_board.h`. It belongs to the Application layer and is an entry point into it.

- `src/bsp_power.c`: `bsp_power.c` defines `BSP_GPIO_Set`, `BSP_PowerDownCustom`, `BSP_PowerUpCustom` and 5 more. It imports `src/bsp_board.h`. It belongs to the Application layer and is an entry point into it.

- `src/sf32lb52_buttons.c`: vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/src/sf32lb52_buttons.c Licensed to the Apache Software Foundation (ASF) under one or more contributor license agreements. See the NOTICE file distribut

- `src/sifli_ap.c`: vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/src/sifli_ap.c Licensed to the Apache Software Foundation (ASF) under one or more contributor license agreements. See the NOTICE file distributed with








## Dependencies (modules this imports)

- `include/board.h`

- `include/drv_io.h`









---

*Built from the code's structure. It states what is there, not why it is that
way. The explanatory prose is a separate, model-written layer.*
