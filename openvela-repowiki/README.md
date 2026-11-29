---
permalink: openvela-repowiki/readme
---

# 黄山派 openvela RepoWiki

> **用途**：给黄山派 openvela 板级 BSP 做一份可离线浏览、可被 AI 检索的代码 Wiki。  
> **索引对象**：`/home/sf/openvela/vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi`  
> **锁定版本**：`9c079cac3a5cce2c392318c641fd6602711eb3fb`（2026-07-15）  
> **索引工具**：Repowise 0.62.0，`--no-prose`，零 API key  
> **生成时间**：2026-11-29  
> **索引规模**：35 个文件 · 185 个符号 · 32 页 Wiki

---

## 1. 为什么选 Repowise

对比过三类方案：

| 方案 | 问题 |
| --- | --- |
| DeepWiki / GitHub Wiki MCP | 主要面向公网仓库，不能索引本地 `dev-ai-contest-2026` 工作区 |
| local-deepwiki-mcp | 能生成本地 Wiki，但需要 OpenAI/Anthropic/Ollama 才能写页面 |
| **Repowise** | 本地索引、`--no-prose` 零模型调用、支持 C/C++/CMake、MCP 原生、OpenCode 已支持 |

Repowise 提供了我们最需要的三件事：

1. **代码结构索引**：文件、符号、调用边、include 关系、git 历史；
2. **可浏览 Wiki**：每个文件/模块/符号一页，共 32 页；
3. **MCP 实时查询**：`get_overview`、`get_context`、`get_symbol`、`get_risk` 等。

它不是“读懂代码”的替代品，而是**把代码结构先索引好，减少每次 grep/翻文件**。

---

## 2. 三层索引

| 层 | 入口 | 用途 |
| --- | --- | --- |
| 人读索引 | [00-索引.md](00-索引.md) | 按问题找页面、按模块找源码 |
| 结构 Wiki | [wiki/README.md](wiki/README.md) | Repowise 导出的 32 页文件/符号 Wiki |
| 实时查询 | Repowise MCP | 问“谁调用这个函数”“改这个文件有什么风险” |

推荐顺序：**先看 `00-索引.md`，再跳 `wiki/`，需要精确代码时用 MCP。**

---

## 3. 快速开始

### 3.1 人读

- 第一次来：读 [01-工作区与仓库地图.md](01-工作区与仓库地图.md)
- 想知道板子怎么启动：读 [02-板级启动链路.md](02-板级启动链路.md)
- 想知道设备节点对应哪个驱动：读 [03-驱动与设备节点.md](03-驱动与设备节点.md)
- 想构建/烧录：读 [04-构建烧录与运行.md](04-构建烧录与运行.md)
- 想查函数/符号：读 [05-源码索引.md](05-源码索引.md)
- 想知道怎么让 AI 查：读 [06-查询手册.md](06-查询手册.md)

### 3.2 命令行

```bash
export PATH="$HOME/.local/bin:$PATH"
cd /home/sf/openvela/vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi

repowise status                  # 索引状态
repowise search "buttons"        # 搜索
repowise context src/sifli_ap.c  # 文件上下文
repowise serve                   # 本地 dashboard（需要 Node 20+）
```

### 3.3 MCP

已在 `/home/sf/SiFli-Wiki/opencode.json` 注册：

```json
"repowise": {
  "type": "local",
  "command": [
    "/home/sf/.local/bin/repowise",
    "mcp",
    "/home/sf/openvela/vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi",
    "--transport",
    "stdio",
    "--tools",
    "standard"
  ]
}
```

在 OpenCode 里可以直接说：

> 用 Repowise 查 `src/sifli_ap.c` 的 `sf32lb52_lchspi_ulp_bringup` 调用了哪些函数。

---

## 4. 目录

```text
openvela-repowiki/
├── README.md                 # 本文件
├── 00-索引.md                # 总索引：按问题/模块/页面
├── 01-工作区与仓库地图.md
├── 02-板级启动链路.md
├── 03-驱动与设备节点.md
├── 04-构建烧录与运行.md
├── 05-源码索引.md
├── 06-查询手册.md
├── source-map.md             # 索引范围、commit、相关但未索引的文件
├── wiki/                     # Repowise 导出的 32 页
│   ├── README.md
│   ├── lckfb_huangshan_pi.md
│   ├── src_sifli_ap.c.md
│   └── ...
└── scripts/
    └── refresh-wiki.sh       # 重新导出 Wiki
```

---

## 5. 边界

- **索引范围只有板级 BSP**：`nuttx/`、`apps/` 没有进这个索引。跨内核/应用层的问题，用 `rg` 或再加一个 Repowise 索引。
- **索引数据是本地 `.repowise/`**：它留在 `lckfb_huangshan_pi/` 下，未纳入 Git；换机器先按第 3 节重新 `repowise init`，再运行刷新脚本。
- **Dashboard 需要 Node 20+**：本机 WSL 目前没装 `node`，`repowise serve` 可能不可用；MCP/CLI 和 Markdown Wiki 不受影响。
- **导出页是结构生成**：`--no-prose` 不调用模型，页面讲“有什么、怎么连”，不讲“为什么这样设计”。设计原因看源码注释、commit、学习文档。
- **行号会漂移**：Wiki 里的行号是索引时的快照；改代码后用 MCP 或 `rg` 重新确认。
- **`i2c get` 不可靠**：这是运行时现象，不是索引问题；传感器数据以 `/dev/lsm6dsl0` 为准。
- **不替代硬件资料**：引脚/电源/器件仍以 `../hardware/` 和原理图 V1.2 为准。

---

## 6. 刷新

代码更新后：

```bash
cd /home/sf/openvela/vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi
repowise update .
repowise export --format markdown -o /tmp/repowise-export
cp /tmp/repowise-export/*.md \
  /home/sf/SiFli-Wiki/黄山派学习计划/openvela-repowiki/wiki/
```

或直接运行：

```bash
./openvela-repowiki/scripts/refresh-wiki.sh
```

刷新后记得更新 `source-map.md` 里的 commit 和生成时间。

---

## 7. 相关入口

- 学习总览：[../progress/2026-11-29-OpenVela学习进度总览.md](../progress/2026-11-29-OpenVela学习进度总览.md)
- 10 周路线：[../07-OpenVela学习路线.md](../07-OpenVela学习路线.md)
- 工作区笔记：[../openvela/README.md](../openvela/README.md)
- O1 证据表：[../openvela/peripheral-check.md](../openvela/peripheral-check.md)
- 硬件/原理图：[../hardware/schematic.md](../hardware/schematic.md)
- 版本锁定：[../openvela/manifest-pinned.xml](../openvela/manifest-pinned.xml)
