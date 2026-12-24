# poor2ritch · 交付清单

> 关键字改名后的端到端生成与交付记录；后追加动态 Logo 资产。
> 仓库：`guoshengfei/brand-kit-studio`（public / MIT）｜分支：`main`

## 生成参数
| 项目 | 值 |
|---|---|
| 关键字 | `poor2ritch` |
| 行业（`--industry`） | 未指定 |
| 调性（`--tone`） | 通用 |
| 配色方案 | 石墨青灰（`#0F766E` / `#14B8A6` / `#EAB308`） |
| 构图母题 | `emblem` |
| 确定性种子 | `11165861378373977476` |

## 交付文件（12 项）
| 文件 | 内容 |
|---|---|
| `01_logo/logo-primary.svg` | 横版主标（静态，自适应字号 51px，SVG 矢量） |
| `01_logo/logo-icon.svg` | 方形图形标（静态） |
| `01_logo/logo-monochrome.svg` | 黑白单色标（商标图样申报用） |
| `01_logo/logo-primary-animated.svg` | 横版主标**动态版**（SMIL 动画，无 JS） |
| `01_logo/logo-icon-animated.svg` | 图形标**动态版**（SMIL 动画，无 JS） |
| `01_logo/LOGO_SPEC.md` | 配色、留白、最小尺寸与使用规范 |
| `02_slogan.md` | 主标语 + 8 条分场景备选 |
| `03_promotion.md` | 三阶段传播策略、渠道矩阵、内容日历、预算与 KPI |
| `04_trademark.md` | 商标申请材料包（未指定行业，已跳过自动选类） |
| `05_patent.md` | 专利申请评估、技术交底书与权利要求指引 |
| `README.md` | 资产包总览 |
| `manifest.json` | 机器可读清单（含设计参数与文件索引） |

## 校验状态
- 本地与仓库文件 SHA-1（git blob）逐一比对全部一致；仓库已开源（public / MIT）。
- 所有 SVG 通过 XML 解析校验；英文长关键字自适应字号生效，未溢出画布；动态版含 SMIL `<animate>` / `<animateTransform>` 元素，静态三态保持不变供商标申报。
- `brand_kit.py` 通过 `py_compile`，沿用 ritch4bitch 试跑中修复的三处逻辑，本次无新增缺陷。

## 合规声明
本资产包中的商标与专利内容为申请材料准备与流程指引，不构成法律意见，亦未代为向国家知识产权局提交任何申请。
`poor2ritch` 为 "poor to rich" 的谐音组合，作为真实商标申请仍需就显著性与在先近似商标进行检索，并核对具体行业的官方区分表类别。
