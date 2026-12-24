# brand-kit-studio · 差异化定位推广文案包（v2）

> **定位口径（统一主线）**：不与 AI Logo 工具比拼视觉创意，而是占据「**中国本土合规 + 零依赖离线 + 申报材料闭环**」这一竞争稀疏的细分生态位。
> 以下文案按各平台语气写好，可直接复制发布；`[...]` 处按实际情况替换。
> 项目地址：https://github.com/guoshengfei/brand-kit-studio

---

## 0. 核心差异化（所有文案共用，四个可验证事实）

| # | 差异化卖点 | 可量化证据 | 同类项目现状 |
|---|---|---|---|
| 1 | **官方数据驱动选类** | 内置中国《类似商品和服务区分表》NCL13-2026 全量 **45 类 / 492 类似群 / 12,517 条目**，按行业词检索真实类别、类似群与项目编号 | 同类品牌工具普遍不含中国官方区分表，选类靠猜或靠大模型 |
| 2 | **申报材料闭环** | 五类资产含 `04_trademark.md`（商标）与 `05_patent.md`（专利评估与交底书），加 Logo / 广告语 / 宣传方案 | 检索到的同类项目最多到 Logo + slogan + style guide，未纳入中国商标/专利申报 |
| 3 | **零依赖离线确定性** | 纯 Python 标准库、无需 API Key、离线可跑；SHA-256 种子派生配色与母题，同一关键字结果可复现 | 相近项目多数依赖大模型 API、Node 或 Docker，输出随机 |
| 4 | **自动入库流水线** | `generate` / `publish` / `run` 与 GitHub Contents API 打通，按路径 SHA 幂等提交 | 同类项目未见内置 GitHub 资产归档流程 |

**一句话定位**：给中国独立开发者与小微品牌用的「离线品牌建档 + 商标/专利申报准备」工具，而不是又一个 AI 画图工具。

---

## 1. V2EX（节点：`分享创造` 或 `程序员`）

**标题**：[开源] 内置中国官方尼斯分类全量数据、零依赖离线的品牌建档工具：一个关键字生成 Logo + 商标/专利申报材料

**正文**：

做一个品牌，最卡人的往往不是画 Logo，而是「名字定了之后，商标到底注册第几类、类似群选哪些、专利该怎么准备」。市面上 AI 生成 Logo 的工具很多，但几乎都不解决中国本土申报这一步，于是做了 `brand-kit-studio`。

它刻意**不和 AI 画图工具比视觉**，而是做「离线品牌建档 + 申报材料准备」：

- **官方数据选类（核心）**：内置中国《类似商品和服务区分表》NCL13-2026 全量数据（45 类 / 492 类似群 / 12,517 条目，MIT）。输入 `--industry 精品咖啡`，自动检索出真实命中项，例如第 30 类 `300026 咖啡`、第 11 类 `110262 电咖啡机`、第 21 类 `210255 咖啡具（餐具）`，而不是靠猜「25 类还是 35 类」。
- **五类资产一次产出**：`01_logo/`（主标/图形标/黑白单色标 SVG + 规范）、`02_slogan.md`、`03_promotion.md`、`04_trademark.md`（分类建议 + 近似检索清单 + 官方流程时限）、`05_patent.md`（发明/实用新型/外观判断 + 技术交底书模板）。
- **零依赖、离线、可复现**：纯 Python 标准库，无 API Key，SHA-256 种子派生配色与母题，同一名字每次结果一致，便于版本管理。
- **自动入库**：`generate` / `publish` / `run` 三个子命令，一键把资产包幂等提交到 GitHub 仓库。

```
python3 brand_kit.py run "你的关键字" --industry "精品咖啡" --tone "高端"
```

定位说清楚：产出的是**结构化初稿与申报准备材料**，不构成法律意见，也不代为向国家知识产权局提交；正式申报仍需近似检索与备案代理人复核。想要更精细的视觉或故事，仓库附了 `prompts/ai_enhance.md` 供 AI 深化。

MIT 许可，完整示例见 `outputs/poor2ritch`。欢迎 star / fork / 提 issue：https://github.com/guoshengfei/brand-kit-studio

---

## 2. 少数派（「效率工具 / 开源」选题）

**标题**：名字起好了，商标第几类却不知道：一个离线小工具把品牌建档和官方分类检索一起做了

**正文要点**：

- 痛点切入：品牌名定下来之后，Logo、slogan、宣传节奏、商标选类、专利判断是一串琐碎但都要做的事；其中「商标到底注册哪几类」最容易踩坑，而多数 AI 品牌工具只管前半段。
- 演示 `generate` → 查看 `outputs/<关键字>/` → `publish`，配 `assets/banner.svg` 与三态 Logo 图。
- 三个「不讨巧」的设计，即上面的差异化表第 1–3 项：**官方区分表真实检索**、**确定性可复现**、**零依赖离线无需 API Key**。特别强调 `04_trademark.md` 会给出类似群与项目编号，可据此直接去中国商标网做近似检索。
- 边界声明：程序产出初稿与材料清单，不代申报、不构成法律意见；广告语需符合《广告法》。
- 结尾附仓库链接与 MIT 许可。

---

## 3. 开源中国（OSChina）／ 掘金

**标题**：[开源] brand-kit-studio：内置中国官方尼斯分类 NCL13-2026 的离线品牌建档 CLI（Python，零依赖）

**正文**：直接复用第 1 节 V2EX 正文，末尾补充「技术栈与结构」：

- 单文件核心 `brand_kit.py`，仅依赖 Python 标准库；资产生成与 GitHub Contents API 提交解耦（`generate` / `publish` / `run`）。
- 数据：`data/nice_classes.jsonl`（NCL13-2026，MIT，源自 `roy-tian/cn-trademarks`）；方法论与可商用字体索引见 `references/`；第三方来源与许可见 `OPEN_SOURCE.md`。
- 提交幂等：按路径 SHA-1（git blob）比对后更新，重复运行不产生冗余提交。
- 合规：MIT，附完整法律与合规边界说明。

---

## 4. Reddit（r/opensource / r/Python）与 Hacker News

**Title**: Show HN: brand-kit-studio – Offline brand-kit CLI with China's full Nice Classification (NCL13-2026) built in for trademark prep

**Body**:

Most AI logo generators stop at visuals. I built a small, dependency-free CLI for the part that actually blocks founders in China: **trademark class selection and filing prep**, plus a full brand kit.

What makes it different:

- **Official data, not guesses**: ships the complete China Nice Classification NCL13-2026 (45 classes / 492 subgroups / 12,517 items, MIT). Passing `--industry` returns real class/subgroup/item codes (e.g. `300026 Coffee`, `110262 Electric coffee makers`) to feed into official similarity search.
- **Filing-oriented deliverables**: SVG logos (including a monochrome mark for trademark filing), taglines, a staged promotion plan, trademark prep docs, and patent type assessment with a technical disclosure template.
- **Offline, deterministic, zero-dependency**: pure Python stdlib, no API key, SHA-256 seed derived from the keyword so output is reproducible for version control.
- **Optional GitHub archival**: `generate` / `publish` / `run` push assets via the Contents API idempotently.

```
python3 brand_kit.py run "your-keyword" --industry "specialty coffee" --tone "premium"
```

Honest scope: outputs are drafts and filing guidance, not legal advice, and nothing is submitted to CNIPA automatically. MIT licensed.

Repo: https://github.com/guoshengfei/brand-kit-studio

---

## 5. 短文案（微博 / X / 朋友圈 / 群分享）

> 开源了个不拼画图、专治「商标第几类」的离线小工具 `brand-kit-studio`：内置中国官方尼斯分类 NCL13-2026 全量 12,517 条，输入行业词直接检索真实类别/类似群/项目编号；顺带生成 Logo（SVG 三态）、广告语、宣传方案与专利交底书模板。Python 标准库离线可跑，MIT 许可。欢迎 star 👉 https://github.com/guoshengfei/brand-kit-studio

---

## 6. 社区回帖统一话术（应对常见质疑）

- **「为什么不直接用 AI 生成 Logo？」**
  定位不同：AI 工具擅长视觉创意，本项目解决的是其通常不覆盖的后半段——中国官方分类检索、商标/专利申报材料准备、离线可复现建档。两者可互补：先用本工具生成结构化初稿与分类建议，再用 `prompts/ai_enhance.md` 让 AI 深化视觉与文案。
- **「能直接帮我注册商标吗？」**
  不能，也不建议任何工具代做。本项目只做材料准备与流程指引，正式申报须由适格主体通过中国商标网办理并由备案代理人复核近似判断。
- **「数据可靠吗？」**
  商标分类数据全量导入自 MIT 许可的 `roy-tian/cn-trademarks`（NCL13-2026）；自动选类仅作初筛，最终以国家知识产权局最新官方文本为准。

---

## 发布前检查清单

1. 确认仓库已公开、MIT 许可、`topics` 与 `assets/banner.svg` 已同步（README 顶部预览可见）。
2. 确认 `outputs/` 下仅保留 `poor2ritch` 示例，且无令牌、私人邮箱等敏感信息。
3. Git 历史仍保留早期示例提交，如介意请先评估是否重写历史（会重置提交记录）。
4. 发布时机：工作日上午 9–11 点或晚间 20–22 点；优先 V2EX「分享创造」与开源中国。
5. 发布后 24–48 小时内留意评论并及时回复，用第 6 节话术统一口径；有 issue 时优先响应。
6. 追踪效果：GitHub Insights → Traffic 查看浏览与克隆来源，据此决定是否追加平台。
