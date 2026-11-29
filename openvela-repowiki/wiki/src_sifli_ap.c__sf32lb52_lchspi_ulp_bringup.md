# Symbol: src/sifli_ap.c::sf32lb52_lchspi_ulp_bringup

# sf32lb52_lchspi_ulp_bringup

**Kind:** function | **Defined in:** `src/sifli_ap.c` | **Estimated complexity:** 33

```
sf32lb52_lchspi_ulp_bringup(void) -> int
```

## Overview

Name: sf32lb52_lchspi_ulp_bringup
Description:
Perform architecture-specific initialization
CONFIG_BOARD_LATE_INITIALIZE=y
Called from board_late_initialize().
CONFIG_BOARD_LATE_INITIALIZE=n && CONFIG_BOARDCTL=y
Called from the NSH library

## Where it is used

Used in 2 resolved places.

- `board_app_initialize` in `src/sifli_ap.c`
- `board_late_initialize` in `src/sifli_ap.c`