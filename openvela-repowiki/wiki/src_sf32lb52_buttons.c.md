# File: src/sf32lb52_buttons.c

# src/sf32lb52_buttons.c

## Overview

vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi/src/sf32lb52_buttons.c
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

It defines `sf32lb52_btnlower_s`, `btn_lowerhalf_s`, `wdog_s` and 4 more. It imports `src/sifli_gpio.c`. It belongs to the Application layer and is an entry point into it.

## Public API

- `sf32lb52_button_initialize(FAR const char *devname) -> int`
- `SF32LB52_BUTTON_KEY2_PIN`: Private Definitions
- `SF32LB52_BUTTON_KEY2_ACTIVE_LOW`
- `SF32LB52_BUTTON_POLL_MS`
- `struct sf32lb52_btnlower_s`: Private Types
- `struct btn_lowerhalf_s`
- `struct wdog_s`

## Depends on

- `src/sifli_gpio.c`
