# 开源资源整合清单

> 本工具包扫描并整合了 GitHub 上以下开源项目的数据、方法论与资源索引。
> 所有整合均遵守各自开源许可证；第三方商标数据仅供选类辅助，不构成法律意见。

## 一、已直接整合（数据 / 方法论）

| 项目 | Star | 许可证 | 整合方式 | 来源 |
|---|---:|---|---|---|
| `roy-tian/cn-trademarks` | — | MIT | 全量导入中国《类似商品和服务区分表》NCL13-2026（45 类 / 492 类似群 / 12,517 条目）至 `data/nice_classes.jsonl`，并内置关键词→类别/类似群/项目编号检索，用于 `04_trademark.md` | https://github.com/roy-tian/cn-trademarks |
| `kaankiziltug/logo-design-skill` | 9.8k | MIT | 提炼其标志类型学、视觉测试与交付变体方法论至 `references/logo_design_playbook.md`，并强化 `prompts/ai_enhance.md` | https://github.com/kaankiziltug/logo-design-skill |
| `arnabbagxd/Brand-building-skills` | 1.0k | MIT | 提炼 29 个品牌技能模块与本工具五类资产的映射至 `references/brand_skills_map.md` | https://github.com/arnabbagxd/Brand-building-skills |
| `jaywcjlove/free-font` | 4.1k | MIT | 整理可商用免费中英文字体索引至 `references/commercial_fonts.md` | https://github.com/jaywcjlove/free-font |

## 二、可作为扩展素材（索引收录，未内嵌大体积文件）

| 项目 | Star | 许可证 | 用途 | 来源 |
|---|---:|---|---|---|
| `tabler/tabler-icons` | 23.1k | MIT | 7,000+ 高质量 SVG 图标，可作图形标/辅助图形参考 | https://github.com/tabler/tabler-icons |
| `simple-icons/simple-icons` | 26.4k | CC0-1.0 | 品牌 SVG 图标库，用于竞品视觉调研（**注意商标权，勿直接冒充自有标志**） | https://github.com/simple-icons/simple-icons |
| `lucide-icons/lucide` | 26.7k | ISC | 线性一致图标集，适合 UI 与 App 图标延展 | https://github.com/lucide-icons/lucide |
| `nordtheme/nord` | 6.9k | MIT | 北极蓝调配色方案 | https://github.com/nordtheme/nord |
| `catppuccin/catppuccin` | 20.0k | MIT | 柔和多主题配色方案 | https://github.com/catppuccin/catppuccin |
| `adobe/leonardo` | 2.2k | Apache-2.0 | 按对比度生成无障碍配色 | https://github.com/adobe/leonardo |
| `jonathanbgn/slogan-generator` | 25 | MIT | 基于约 1 万条标语微调的 GPT-2 标语生成器（研究参考） | https://github.com/jonathanbgn/slogan-generator |
| `gil-son/llm-brand-generator` | 10 | MIT | LLM 品牌名/标语/概念视觉生成（架构参考） | https://github.com/gil-son/llm-brand-generator |

## 三、许可证与合规说明

- `data/nice_classes.jsonl` 与 `data/LICENSE.cn-trademarks.txt` 来自 `roy-tian/cn-trademarks`（MIT License, Copyright (c) 2026 Roy Tian），依 MIT 条款保留版权声明。
- 方法论与字体清单为**归纳摘要与索引**，非原项目文件的逐字复制；使用第三方图标或字体时请回溯其原始许可证。
- **商标数据局限**：区分表条目会随尼斯版本与官方修订更新，自动匹配仅用于初筛，正式申报须以国家知识产权局最新官方文本及代理机构复核为准。
- **字体商用**：即便标注「免费可商用」，具体授权范围（如是否允许 embed、改制、Logo 注册商标）以字体本身授权协议为准，商用前务必二次确认。
- **图标与商标权**：`simple-icons` 等库中的图形多受相应品牌商标保护，仅可用于竞品分析与灵感参考，不得直接作为自有品牌标志申请注册。
