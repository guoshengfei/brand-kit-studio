# brand-kit-studio · 品牌一条龙服务

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg) ![NCL13--2026](https://img.shields.io/badge/NCL-13--2026-teal.svg)

![brand-kit-studio 宣传横幅](assets/banner.svg)

> 输入一个关键字，自动生成 **Logo、广告语、宣传方式、商标申请、专利申请** 五类资产，并可一键提交到你的 GitHub 仓库。

## 效果预览

随附示例 `poor2ritch`（配色「石墨青灰」／母题 `emblem`）的静态与动态矢量标志：

| 动态主标 ✨ | 动态图形标 ✨ | 静态黑白单色标（商标申报用） |
|---|---|---|
| ![动态主标](outputs/poor2ritch/01_logo/logo-primary-animated.svg) | ![动态图形标](outputs/poor2ritch/01_logo/logo-icon-animated.svg) | ![单色标](outputs/poor2ritch/01_logo/logo-monochrome.svg) |

| 静态主标 | 静态图形标 |
|---|---|
| ![主标](outputs/poor2ritch/01_logo/logo-primary.svg) | ![图形标](outputs/poor2ritch/01_logo/logo-icon.svg) |

> 动态版采用 SVG 内嵌 SMIL 动画，无需 JS / 外部依赖，浏览器直接打开或作为 `<img>` 引用即可播放；商标申报请使用静态黑白稿。

完整资产包见 [`outputs/poor2ritch/`](outputs/poor2ritch/README.md)。

## 快速开始

```bash
# 1. 仅生成到本地 outputs/<关键字>/
python3 brand_kit.py generate "poor2ritch" --industry 精品咖啡 --tone 高端

# 2. 生成并一键提交到仓库 brand-kit-studio
python3 brand_kit.py run "poor2ritch" --industry 精品咖啡 --tone 高端

# 3. 对已生成的资产包单独重新提交
python3 brand_kit.py publish "poor2ritch"
```

仓库内 `outputs/poor2ritch/` 为随附的完整示例资产包。

参数说明：

| 参数 | 说明 | 默认值 |
|---|---|---|
| `keyword` | 品牌关键字（必填） | — |
| `--industry` | 行业 / 业务场景 | 空 |
| `--tone` | 调性：`通用` / `高端` / `年轻` / `科技` / `温暖` | `通用` |
| `--out` | 本地输出根目录 | `./outputs` |
| `--owner` / `--repo` / `--branch` | 目标 GitHub 仓库 | `guoshengfei` / `brand-kit-studio` / `main` |
| `--token` | GitHub 令牌 | 自动读取 `GITHUB_TOKEN` 或 `~/.git-credentials` |
| `--no-toolkit` | 仅提交资产包，不提交工具包源码 | 关闭 |

## 五类交付物

| # | 目录 / 文件 | 内容 |
|---|---|---|
| 1 | `01_logo/` | 静态三态 + **动态主标/图形标**（SVG 矢量，内嵌 SMIL 动效）+ 设计规范（配色、留白、最小尺寸） |
| 2 | `02_slogan.md` | 主标语 + 8 条分场景备选广告语 |
| 3 | `03_promotion.md` | 分阶段传播策略、渠道矩阵、首月内容日历、预算分配、KPI 与合规提示 |
| 4 | `04_trademark.md` | 商标申请材料包、尼斯分类建议、近似检索清单、官方流程与时限 |
| 5 | `05_patent.md` | 发明/实用新型/外观设计判断、可专利性自查、技术交底书模板、权利要求指引 |

每次运行还会生成 `README.md`（资产包总览）与 `manifest.json`（设计种子、配色与文件索引）。

## 设计机制

- **确定性设计系统**：以关键字的 SHA-256 作为种子，稳定派生配色方案（8 套）与构图母题（轨道 / 棱镜 / 波浪 / 叶脉 / 网格 / 徽章），同一关键字重复生成结果一致，便于版本管理。
- **官方商标区分表检索**：整合中国《类似商品和服务区分表》NCL13-2026 全量数据（45 类 / 492 类似群 / 12,517 条目，MIT 许可），`04_trademark.md` 会按行业关键词自动检索命中的大类、类似群与项目编号，辅助选类。
- **开源方法论加持**：内置 Logo 设计方法论摘录、29 个品牌技能模块映射与可商用免费字体索引（见 `references/`），并支持 `prompts/ai_enhance.md` 的 AI 深度定制。
- **矢量优先**：Logo 输出为 SVG，可无损缩放、可直接编辑，且黑白单色稿符合商标图样申报习惯。
- **零依赖**：仅使用 Python 标准库，无需安装任何第三方包，也不需要 LLM API Key 即可离线运行。

## 两种使用模式

1. **离线确定性模式（本工具）**：运行 `python3 brand_kit.py run "<关键字>"`，秒级生成结构化初稿并自动提交到私人仓库。适合快速建档、批量产出与版本化留存。
2. **AI 深度定制模式（推荐配合 WorkBuddy）**：把 `prompts/ai_enhance.md` 中的提示词连同关键字发给 WorkBuddy，可由 AI 进一步生成更贴合行业的品牌故事、定制 SVG 图形、差异化文案与更精准的类别/专利策略，再覆盖对应文件后执行 `publish` 提交。

## 仓库与权限

- 本仓库现已**开源（public）**，向本仓库提交的内容将公开可见，请勿提交含敏感信息的品牌资产。
- 若目标仓库不存在，程序仍默认创建**私人仓库**（`auto_init: true`），避免首次使用时资产外泄。
- 令牌读取优先级：`--token` > 环境变量 `GITHUB_TOKEN` > `~/.git-credentials` 中的 `gho_` / `ghp_` / `github_pat_` 令牌，需具备 `repo` 权限。

## 开源资源整合

已扫描并整合 GitHub 开源项目：中国商标区分表数据（`roy-tian/cn-trademarks`）、Logo 设计方法论（`kaankiziltug/logo-design-skill`）、品牌技能体系（`arnabbagxd/Brand-building-skills`）、可商用字体索引（`jaywcjlove/free-font`）等，详见 `OPEN_SOURCE.md` 与 `references/`。所有第三方数据均遵守其 MIT / CC0 / OFL 等许可证。

## 重要法律与合规声明

1. 本工具生成的商标与专利文档仅为**申请材料准备与流程指引**，**不构成法律意见，也不代表已向国家知识产权局提交任何申请**。
2. 商标注册须由适格主体通过「中国商标网 · 商标网上服务系统」（sbj.cnipa.gov.cn）办理，涉及在先权利检索与近似判断，强烈建议委托备案商标代理机构复核。
3. 专利申请须通过「专利业务办理系统」（cponline.cnipa.gov.cn）或备案专利代理师办理，技术方案须真实完整且具备新颖性、创造性、实用性。
4. 广告文案须符合《中华人民共和国广告法》，商标图样与字体、图片、音乐素材需确认商用授权。
5. 官方规费、分类版本与审查周期以国家知识产权局最新公告为准。

## 许可证

本项目采用 [MIT License](LICENSE)。第三方数据与资料来源及各自许可见 `OPEN_SOURCE.md`。
