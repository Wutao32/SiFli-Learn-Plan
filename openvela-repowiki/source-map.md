---
permalink: openvela-repowiki/source-map
---

# 索引范围与源码地图

> 这份 Wiki 是“板级 BSP 的结构索引”，不是整个 openvela 工作区的索引。  
> 下面写清楚：索引了什么、版本是什么、哪些相关文件没进索引、去哪找。

---

## 1. 索引元数据

| 项目 | 值 |
| --- | --- |
| 索引路径 | `/home/sf/openvela/vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi` |
| Git 仓库 | `vendor/sifli`（Gitee: `open-vela/vendor_sifli`） |
| Commit | `9c079cac3a5cce2c392318c641fd6602711eb3fb` |
| Commit 日期 | 2026-07-15 11:59:27 +0800 |
| Commit 说明 | `boards/lckfb_huangshan_pi: pack HAP apps and font into romfs` |
| 索引工具 | Repowise 0.62.0 |
| 索引模式 | `--no-prose`（零模型调用、零 API key） |
| 索引时间 | 2026-11-29 |
| 扫描文件 | 48 |
| 纳入索引 | 35 |
| 符号 | 185 |
| Wiki 页 | 32 |
| 健康分 | 9.68 / 10（Excellent） |
| 语义检索 | 关闭（`embedder: mock`） |

---

## 2. 纳入索引的板级文件

```text
CMakeLists.txt
Kconfig
README.md
README_zh-cn.md
configs/nsh/defconfig
include/board.h
include/drv_io.h
include/nsh_romfsimg.h
scripts/Make.defs
scripts/ld.script
src/CMakeLists.txt
src/Makefile
src/board.h
src/bsp_board.h
src/bsp_init.c
src/bsp_lcd_tp.c
src/bsp_pinmux.c
src/bsp_power.c
src/lckfb_huangshan_pi.h
src/md5_test.c
src/sf32lb52_buttons.c
src/sifli_ap.c
src/sifli_gpio.c
src/etc/...（启动脚本、字体、QuickApp 示例）
```

完整列表以 `repowise status` / `.repowise/skipped_files.txt` 为准。

---

## 3. 相关但未索引的文件

这些文件不在板级目录，但对理解黄山派 openvela 很关键。查它们用 `rg` 或编辑器。

### 3.1 思澈共享驱动

| 文件 | 作用 | 本地路径 |
| --- | --- | --- |
| `ft6146.c` / `ft6146.h` | FT6146 触摸驱动 | `vendor/sifli/boards/sf32lb52/drivers/input/` |
| `co5300.c` | CO5300 AMOLED 驱动 | `vendor/sifli/boards/sf32lb52/drivers/lcd/` |
| `sf32lb_lcd.c` / `.h` | LCD 适配层 | `vendor/sifli/boards/sf32lb52/drivers/lcd/` |

### 3.2 NuttX 内核

| 文件 | 作用 |
| --- | --- |
| `nuttx/drivers/sensors/lsm6dsl.c` | LSM6DSL/LSM6DS3 传感器驱动 |
| `nuttx/drivers/input/button_upper.c` | 按键 upper-half |
| `nuttx/drivers/input/button_lower.c` | 按键 lower-half 注册 |
| `nuttx/drivers/lcd/...` | framebuffer/LCD 框架 |
| `nuttx/include/nuttx/input/buttons.h` | 按键 ioctl 定义 |

### 3.3 应用示例

| 文件 | 作用 |
| --- | --- |
| `apps/examples/buttons/buttons_main.c` | `buttons` 命令 |
| `apps/examples/lsm6dsl_reader/lsm6dsl_reader_main.c` | `lsm6dsl_reader` 命令 |
| `apps/graphics/lvgl/...` | LVGL 集成 |

### 3.4 构建与产物

| 路径 | 作用 |
| --- | --- |
| `/home/sf/openvela/nuttx` | NuttX 内核仓库 |
| `/home/sf/openvela/apps` | NuttX 应用仓库 |
| `/home/sf/openvela/cmake_out/lckfb_huangshan_pi_nsh/nuttx.bin` | 构建产物 |
| `/home/sf/openvela/manifest-pinned.xml` | 工作区版本锁定（副本在 `../openvela/`） |

---

## 4. 源码链接

- 板级目录（Gitee，锁定 commit）：  
  <https://gitee.com/open-vela/vendor_sifli/tree/9c079cac3a5cce2c392318c641fd6602711eb3fb/boards/sf32lb52/lckfb_huangshan_pi>
- 共享驱动：  
  <https://gitee.com/open-vela/vendor_sifli/tree/9c079cac3a5cce2c392318c641fd6602711eb3fb/boards/sf32lb52/drivers>
- NuttX：<https://github.com/apache/nuttx>
- openvela：<https://github.com/open-vela>

---

## 5. 刷新流程

```bash
export PATH="$HOME/.local/bin:$PATH"
cd /home/sf/openvela/vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi

# 1. 更新索引（代码改动后）
repowise update .

# 2. 导出 Markdown
rm -rf /tmp/repowise-export
repowise export --format markdown -o /tmp/repowise-export

# 3. 覆盖本仓库 wiki
cp /tmp/repowise-export/*.md \
  /home/sf/SiFli-Wiki/黄山派学习计划/openvela-repowiki/wiki/
```

或：

```bash
./openvela-repowiki/scripts/refresh-wiki.sh
```

刷新后更新本文件的 Commit、日期、页数。

---

## 6. 已知限制

- Repowise 把 `src/etc/data/app/*/app.js` 当成入口点，这是 QuickApp 资源，不是 C 启动入口；看启动链路以 `src/sifli_ap.c` 为准。
- `--no-prose` 页面是结构生成，不含设计解释；设计原因看源码注释/commit/学习文档。
- C 跨文件调用边可能有未解析项；`callers_basis.guessed_share` 可以判断可信度。
- 行号会随代码变化；用 `repowise symbol` 或 `rg` 复核。
