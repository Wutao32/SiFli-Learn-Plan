# File: src/sifli_gpio.c

# src/sifli_gpio.c

## Overview

vendor/sifli/boards/sf32lb56x-hdk/src/sf32lb_gpio.c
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

It defines `sifli_gpio_dev_s`, `gpio_dev_s`, `sifli_gpint_dev_s` and 2 more. It is imported by `src/sf32lb52_buttons.c` and `src/sifli_ap.c`. It imports `include/board.h` and `src/lckfb_huangshan_pi.h`. It belongs to the Application layer.

## Public API

- `sifli_gpio_initialize(void) -> int`: Name: stm32_gpio_initialize Description: Initialize GPIO drivers for use with /apps/examples/gpio
- `struct sifli_gpio_dev_s`: Private Types
- `struct gpio_dev_s`
- `struct sifli_gpint_dev_s`
- `struct sifli_gpio_dev_s`

## Used by

- `src/sf32lb52_buttons.c`, `src/sifli_ap.c`

## Depends on

- `include/board.h`
- `src/lckfb_huangshan_pi.h`
