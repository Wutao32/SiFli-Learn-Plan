# How It Works

# How It Works

Traced from the entry points outward: which files each run touches, in order. What happens at each hop is not derivable from the call graph, so this page shows the shape of execution rather than the behaviour.

## Shape

`lckfb_huangshan_pi` looks like a **module**, based on:

- no service / CLI / library signal — treating as module collection






## Entry points

- `src/etc/data/app/com.application.lyra.demo/app.js`

- `src/etc/data/app/com.calculator.vela/app.js`




## Traced flows




### From `src/sifli_ap.c::sf32lb52_lchspi_ulp_bringup`



1. `src/sifli_ap.c::sf32lb52_lchspi_ulp_bringup`

2. `src/sifli_ap.c::sf32lb52_tfcard_initialize`

3. `src/sifli_ap.c::sf32lb52_spi1_getbus`






### From `src/bsp_init.c::BSP_IO_Init`



1. `src/bsp_init.c::BSP_IO_Init`

2. `src/bsp_pinmux.c::BSP_PIN_Init`

3. `src/bsp_pinmux.c::BSP_PIN_Common`

4. `src/bsp_pinmux.c::board_pinmux_psram_func3`






### From `src/bsp_pinmux.c::BSP_PIN_Init`



1. `src/bsp_pinmux.c::BSP_PIN_Init`

2. `src/bsp_pinmux.c::BSP_PIN_Common`

3. `src/bsp_pinmux.c::board_pinmux_psram_func3`






## Reading order

The guided tour walks these in sequence.

1. README.md. Start here for the end-to-end picture before diving into the code.
   - `README.md`


2. app.js. An entry point — execution and imports fan out from here.
   - `src/etc/data/app/com.application.lyra.demo/app.js`


3. app.js. An entry point — execution and imports fan out from here.
   - `src/etc/data/app/com.calculator.vela/app.js`


4. sifli_ap.c. The walk's anchor — the entry point above only wires the app together, so the tour follows the file whose imports fan out the widest.
   - `src/sifli_ap.c`


5. drv_io.h. Directly imported by the anchor above; a core collaborator.
   - `include/drv_io.h`


6. board.h. Directly imported by the anchor above; a core collaborator.
   - `include/board.h`


7. lckfb_huangshan_pi.h. Directly imported by the anchor above; a core collaborator.
   - `src/lckfb_huangshan_pi.h`


8. sifli_gpio.c. Directly imported by the anchor above; a core collaborator.
   - `src/sifli_gpio.c`



---

*Built from the code's structure. It states what is there, not why it is that
way. The explanatory prose is a separate, model-written layer.*