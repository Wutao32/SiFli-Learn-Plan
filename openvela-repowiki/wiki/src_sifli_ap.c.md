# File: src/sifli_ap.c

# src/sifli_ap.c

## Overview

vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/src/sifli_ap.c
Licensed to the Apache Software Foundation (ASF) under one or more
contributor license agreements.  See the NOTICE file distributed with
this work for additional information regarding copyright ownership.  The
ASF licenses this file to you under the Apache License, Version 2.0 (the
"License"); you may not use this file except in compliance with the
License.  You may obtain a copy of the License at
http://www.apache.org/licenses/LICENSE-2.0
Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.  See the
License for the specific language governing permissions and limitations
under the License.

It defines `sf32lb_adc_init`, `sf32lb_nor_automount`, `sf32lb_iwdginitialize` and 21 more. It imports 4 files from this repository. It belongs to the Application layer and is an entry point into it.

## Public API

- `ft6146_touch_initialize(struct i2c_master_s *i2c, uint32_t irq_pin)`
- `sf32lb52_lchspi_ulp_bringup(void) -> int`: Name: sf32lb52_lchspi_ulp_bringup Description: Perform architecture-specific initialization CONFIG_BOARD_LATE_INITIALIZE=y Called from boar…
- `sf32lb_adc_init(const char *devpath)`
- `sf32lb_nor_automount(int minor, int block_offset, int block_count)`
- `sf32lb_iwdginitialize(const char *devpath)`
- `sf32lb52_bt_initialize(void)`
- `SF32LB52_NOR_FS_OFFSET_BLOCKS`
- `SF32LB52_NOR_FS_SIZE_BLOCKS`
- `SF32LB52_SPI1_PORT`
- `SF32LB52_LSM6DS3_I2C_BUS`
- `SF32LB52_LSM6DS3_DEVPATH`
- `SF32LB52_LSM6DS3_LDO_PIN`
- `SF32LB52_LSM6DS3_INT_PIN`
- `SF32LB52_TFCARD_SPI_PORT`
- `SF32LB52_TFCARD_SLOT`
- `SF32LB52_TFCARD_MINOR`
- `SF32LB52_TFCARD_MOUNTPOINT`
- `LCD_INIT_TASK_STACKSIZE`
- `LCD_INIT_TASK_PRIORITY`
- `board_early_initialize(void) -> void`
- `board_late_initialize(void) -> void`
- `board_app_initialize(uintptr_t arg) -> int`: Name: board_app_initialize Description: Perform application specific initialization.
- `board_reset(int status) -> int`
- `board_app_finalinitialize(uintptr_t arg) -> int`

## Depends on

- `include/drv_io.h`, `include/board.h`
- `src/lckfb_huangshan_pi.h`, `src/sifli_gpio.c`
