# Include

# Include

`include`

**Language:** cpp | **Files:** 3 | **Public symbols:** 65 / 65


Covers the 3 source files in include. Does not cover code outside those directories, which is documented on its own pages.




## Overview

Include covers 3 cpp files across 1 directory, exposing 65 public symbols. It sits centrally in the import graph (mean PageRank 0.0667); is imported by 4 other modules.



## Files

Highest-PageRank first: the order to read them in.

- `include/drv_io.h`: `drv_io.h` defines `HAL_MspInit`, `BSP_IO_Init`, `BSP_GetFlash1DIV` and 56 more. It is imported by `src/bsp_board.h` and `src/sifli_ap.c`. It belongs to the API layer, and other layers import it.

- `include/board.h`: vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/include/board.h Licensed to the Apache Software Foundation (ASF) under one or more contributor license agreements. See the NOTICE file distributed with

- `include/nsh_romfsimg.h`: vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/include/nsh_romfsimg.h Licensed to the Apache Software Foundation (ASF) under one or more contributor license agreements. See the NOTICE file distribut










## Dependents (modules that import this)

- `src/Makefile`

- `src/bsp_board.h`

- `src/sifli_ap.c`

- `src/sifli_gpio.c`







---

*Built from the code's structure. It states what is there, not why it is that
way. The explanatory prose is a separate, model-written layer.*
