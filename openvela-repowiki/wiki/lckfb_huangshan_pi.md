# Repository Overview: lckfb_huangshan_pi

# Repository Overview: lckfb_huangshan_pi

**Files:** 35 | **Lines:** 6413

## Project Summary


`lckfb_huangshan_pi` is a c codebase of 35 files. Execution starts at `src/etc/data/app/com.application.lyra.demo/app.js`, `src/etc/data/app/com.calculator.vela/app.js`. Dependency analysis splits it into 10 clusters, led by **drv_io**, **board**, **readme**.




## System map

The main parts of lckfb_huangshan_pi and how they connect.

```mermaid
flowchart TB
  subgraph tier_actor["Who uses it"]
    direction LR
    n_actor_user(["<b>User</b><br/><small>Uses the system</small>"]):::actor
  end
  subgraph tier_surface["Ways in"]
    direction LR
    n_src["<b>src</b><br/><small>10 C files</small>"]:::surface
  end
  subgraph tier_engine["Engine"]
    direction LR
    n_include["<b>include</b><br/><small>3 C++ files</small>"]:::engine
  end
  n_actor_user -->|"uses"| n_src
  n_src -->|"imports"| n_include
  click n_src "?page=module_page%3Asrc" "Open the src page"
  click n_include "?page=module_page%3Ainclude" "Open the include page"
  classDef actor stroke-dasharray:4 4
  classDef surface stroke-width:2px
  classDef engine stroke-width:1px
```

## Primary Execution Flows

- `src/sifli_ap.c::sf32lb52_lchspi_ulp_bringup` (3 steps)

- `src/bsp_init.c::BSP_IO_Init` (4 steps)

- `src/bsp_pinmux.c::BSP_PIN_Init` (3 steps)

- `src/bsp_lcd_tp.c::BSP_LCD_PowerUp` (3 steps)




## Architectural Clusters
Groups of files that depend on each other far more than on the rest of the repo.

- **drv_io**: 7 files (cohesion 0.29)

- **board**: 6 files (cohesion 0.53)

- **readme**: 1 files (cohesion 1.0)

- **readme_zh-cn**: 1 files (cohesion 1.0)

- **include**: 1 files (cohesion 1.0)

- **etc/data**: 1 files (cohesion 1.0)

- **etc/data (1)**: 1 files (cohesion 1.0)

- **etc/data (1)**: 1 files (cohesion 1.0)

- **etc/data (1)**: 1 files (cohesion 1.0)

- **etc/data (1)**: 1 files (cohesion 1.0)










## Codebase health signals
- **Hotspots:** 1 files are both high-churn and high-complexity
- **Stable core:** 0 files unchanged in 90+ days
- **Most changed (90d):** `boards/sf32lb52/lckfb_huangshan_pi/src/sifli_ap.c`, `boards/sf32lb52/lckfb_huangshan_pi/src/bsp_lcd_tp.c`, `boards/sf32lb52/lckfb_huangshan_pi/src/bsp_pinmux.c`
- **Oldest file:** `boards/sf32lb52/lckfb_huangshan_pi/include/board.h` (42 days)


---

*Built from the code's structure. It states what is there, not why it is that
way. The explanatory prose is a separate, model-written layer.*