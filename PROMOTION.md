# brand-kit-studio · 多平台推广文案包

> 以下文案均已按各平台语气写好，可直接复制发布；方括号 `[...]` 处请按实际情况替换。
> 项目地址：https://github.com/guoshengfei/brand-kit-studio

---

## 1. V2EX（节点：`分享创造` 或 `程序员`）

**标题**：开源了一个零依赖的品牌一条龙工具：输入关键字生成 Logo / 广告语 / 宣传方案 / 商标与专利材料

**正文**：

最近做了个有意思的小工具 `brand-kit-studio`，发出来给大家看看，也欢迎提意见。

一句话：输入一个关键字，一条命令产出五类品牌资产并自动提交到 GitHub 仓库。

- `01_logo/`：主标、图形标、黑白单色标（SVG 矢量）+ 配色/留白/最小尺寸规范
- `02_slogan.md`：主标语 + 8 条分场景广告语
- `03_promotion.md`：三阶段传播策略、渠道矩阵、内容日历、预算与 KPI
- `04_trademark.md`：接入中国《类似商品和服务区分表》NCL13-2026 全量 12,517 条，按行业关键词检索真实类别/类似群/项目编号
- `05_patent.md`：发明/实用新型/外观判断、可专利性自查与技术交底书模板

设计上用关键字 SHA-256 作种子派生配色与构图母题，同一关键字结果可复现，不同关键字有差异；纯 Python 标准库、零依赖、离线可跑，不需要任何 API Key。

```
python3 brand_kit.py run "你的关键字" --industry "精品咖啡" --tone "高端"
```

仓库里放了一个完整示例 `outputs/poor2ritch`。定位是「初稿 + 建档」，商标与专利部分只做材料准备与流程指引，不构成法律意见，也不代为申报；追求深度定制的话附了 AI 提示词模板。

MIT 许可，欢迎 star / fork / 提 issue：https://github.com/guoshengfei/brand-kit-studio

---

## 2. 少数派（适合「效率工具 / 开源」选题）

**标题**：给想法起个名字之后：一个命令生成整套品牌初稿，还顺带查了官方商标分类

**正文要点**：

- 从「有了一个品牌名，却卡在 Logo、slogan、商标选类」的真实痛点切入。
- 演示 `generate` → 查看 `outputs/<关键字>/` → `publish` 的完整流程，配 `assets/banner.svg` 与三态 Logo 图。
- 重点讲两个「不讨巧」的设计：
  1. **确定性而非随机**：同一个名字每次生成结果一致，方便版本管理与反复打磨；
  2. **商标选类接真实数据**：内置 NCL13-2026 官方区分表 45 类 / 492 类似群 / 12,517 条目，比"猜 25 类 / 35 类"靠谱。
- 明确边界：程序产出的是结构化初稿与申报材料清单，正式商标/专利申报仍需搜索引擎与备案代理人复核；广告语需符合《广告法》。
- 结尾附仓库链接与 MIT 许可。

---

## 3. 开源中国（OSChina）／ 掘金

**标题**：[开源] brand-kit-studio：关键词驱动的品牌资产自动生成工具（Python，零依赖）

**正文**：直接复用第 1 节 V2EX 正文，末尾补充「技术栈与结构」：

- 单文件核心 `brand_kit.py`，仅依赖 Python 标准库；资产生成与 GitHub Contents API 提交解耦（`generate` / `publish` / `run` 三个子命令）。
- 数据：`data/nice_classes.jsonl`（NCL13-2026，MIT）；方法论：`references/`；第三方来源与许可见 `OPEN_SOURCE.md`。
- 提交幂等：按路径 SHA 比对后更新，重复运行不产生冗余提交。

---

## 4. Reddit（r/opensource / r/Python）与 Hacker News

**Title**: Show HN: brand-kit-studio – Generate a full brand kit from one keyword, offline and dependency-free

**Body**:

I built an open-source CLI that turns a single keyword into a structured brand kit, with no third-party dependencies and no API key required:

- Vector SVG logos (primary / icon / monochrome for trademark filing) derived deterministically from a SHA-256 seed of the keyword
- Taglines and a staged promotion plan
- Trademark preparation docs backed by the **full China Nice Classification NCL13-2026** dataset (45 classes / 492 subgroups / 12,517 items), matched against the industry term
- Patent type assessment and technical disclosure template

```
python3 brand_kit.py run "your-keyword" --industry "specialty coffee" --tone "premium"
```

Everything is generated locally; it can optionally push results to a GitHub repo via the Contents API. MIT licensed, with an emphasis on reproducible output and honest compliance boundaries (outputs are drafts and filing guidance, not legal advice).

Repo: https://github.com/guoshengfei/brand-kit-studio

---

## 5. 短文案（微博 / X / 朋友圈 / 群分享）

> 开源了一个零依赖小工具 `brand-kit-studio`：输入一个关键字，自动生成 Logo（SVG 三态）、广告语、宣传方案、商标与专利申请材料，商标选类还接了官方尼斯分类全量数据。Python 标准库即可离线跑，MIT 许可。欢迎 star 👉 https://github.com/guoshengfei/brand-kit-studio

---

## 发布前检查清单

1. 确认仓库已公开、MIT 许可与 `assets/banner.svg` 已同步（见 README 顶部预览）。
2. 确认 `outputs/` 下仅保留 `poor2ritch` 示例，且无令牌、私人邮箱等敏感信息。
3. Git 历史仍保留早期示例提交，如介意请先评估是否重写历史（会重置提交记录）。
4. 发布时机：工作日上午 9–11 点或晚间 20–22 点，社区活跃度较高。
5. 发布后 24–48 小时内留意评论并及时回复；有 issue 时优先响应，有助于提升项目权重。
6. 追踪效果：GitHub Insights → Traffic 可查看浏览与克隆来源，据此决定是否追加平台。
