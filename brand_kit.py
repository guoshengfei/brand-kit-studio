#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
brand-kit-studio —— 关键词驱动的品牌一条龙资产生成器

输入一个关键字，即可产出：
  1. Logo（SVG 矢量：主标 / 图形标 / 单色标 + 设计规范）
  2. 广告语（主标语 + 多场景备选）
  3. 宣传方式（分阶段渠道矩阵、内容日历、KPI、预算建议）
  4. 商标申请材料包（分类建议、检索清单、材料清单、官方流程）
  5. 专利申请评估与材料包（类型判断、交底书、权利要求指引、官方流程）
并可选一键提交到指定的 GitHub 私人仓库。

零第三方依赖，仅使用 Python 标准库。

用法示例：
  python3 brand_kit.py generate "星澜" --industry 精品咖啡 --tone 高端
  python3 brand_kit.py publish  "星澜" --repo brand-kit-studio
  python3 brand_kit.py run      "星澜" --repo brand-kit-studio
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_REPO = "brand-kit-studio"
DEFAULT_OWNER = "guoshengfei"

# ---------------------------------------------------------------------------
# 确定性设计系统：由关键字派生稳定的配色与构图，保证同一关键字产出一致
# ---------------------------------------------------------------------------

PALETTES: list[dict[str, str]] = [
    {"name": "深海靛蓝", "primary": "#1E3A8A", "secondary": "#3B82F6", "accent": "#F59E0B", "ink": "#0F172A", "bg": "#F8FAFC"},
    {"name": "松林墨绿", "primary": "#14532D", "secondary": "#16A34A", "accent": "#D97706", "ink": "#14281D", "bg": "#F6FBF7"},
    {"name": "赤陶暖橙", "primary": "#9A3412", "secondary": "#EA580C", "accent": "#0D9488", "ink": "#2A1810", "bg": "#FFF9F5"},
    {"name": "暮紫星云", "primary": "#4C1D95", "secondary": "#8B5CF6", "accent": "#EC4899", "ink": "#1E1033", "bg": "#FAF7FF"},
    {"name": "石墨青灰", "primary": "#0F766E", "secondary": "#14B8A6", "accent": "#EAB308", "ink": "#0B2422", "bg": "#F5FBFA"},
    {"name": "绛红朱砂", "primary": "#881337", "secondary": "#E11D48", "accent": "#FB923C", "ink": "#2B0C18", "bg": "#FFF7F9"},
    {"name": "鎏金藏青", "primary": "#172554", "secondary": "#CA8A04", "accent": "#38BDF8", "ink": "#0B1224", "bg": "#FAFAF5"},
    {"name": "雾蓝瓷白", "primary": "#1E40AF", "secondary": "#60A5FA", "accent": "#F472B6", "ink": "#111C33", "bg": "#F7FAFF"},
]

MOTIFS = ["orbit", "prism", "wave", "leaf", "grid", "emblem"]


def seed_of(keyword: str) -> int:
    return int(hashlib.sha256(keyword.encode("utf-8")).hexdigest()[:16], 16)


def design_system(keyword: str) -> dict[str, Any]:
    s = seed_of(keyword)
    return {
        "palette": PALETTES[s % len(PALETTES)],
        "motif": MOTIFS[(s // 7) % len(MOTIFS)],
        "seed": s,
    }


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


# ---------------------------------------------------------------------------
# 1. Logo 生成（SVG 矢量，可编辑、可直接用于商标图样）
# ---------------------------------------------------------------------------

def motif_shapes(motif: str, p: dict[str, str]) -> str:
    c1, c2, ac = p["primary"], p["secondary"], p["accent"]
    if motif == "orbit":
        return f"""
    <circle cx="100" cy="100" r="58" fill="none" stroke="{c1}" stroke-width="9"/>
    <circle cx="100" cy="100" r="38" fill="none" stroke="{c2}" stroke-width="5" stroke-dasharray="150 40"/>
    <ellipse cx="100" cy="100" rx="76" ry="28" fill="none" stroke="{ac}" stroke-width="5" transform="rotate(-28 100 100)"/>
    <circle cx="100" cy="100" r="15" fill="{c1}"/>
    <circle cx="166" cy="66" r="8" fill="{ac}"/>"""
    if motif == "prism":
        return f"""
    <polygon points="100,26 168,140 32,140" fill="none" stroke="{c1}" stroke-width="9" stroke-linejoin="round"/>
    <polygon points="100,58 140,130 60,130" fill="{c2}" opacity="0.85"/>
    <circle cx="100" cy="108" r="12" fill="{ac}"/>
    <line x1="100" y1="26" x2="100" y2="58" stroke="{ac}" stroke-width="4"/>"""
    if motif == "wave":
        return f"""
    <path d="M28 118 Q64 66 100 118 T172 118" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>
    <path d="M28 142 Q64 90 100 142 T172 142" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round" opacity="0.85"/>
    <path d="M28 94 Q64 42 100 94 T172 94" fill="none" stroke="{ac}" stroke-width="5" stroke-linecap="round" opacity="0.9"/>
    <circle cx="100" cy="52" r="11" fill="{c1}"/>"""
    if motif == "leaf":
        return f"""
    <path d="M56 150 C56 84 104 46 156 44 C154 104 116 150 56 150 Z" fill="{c2}" opacity="0.9"/>
    <path d="M56 150 C84 118 116 88 156 44" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>
    <path d="M56 150 C62 118 78 96 100 80" fill="none" stroke="{ac}" stroke-width="4" stroke-linecap="round"/>
    <circle cx="146" cy="54" r="7" fill="{ac}"/>"""
    if motif == "grid":
        return f"""
    <rect x="40" y="40" width="56" height="56" rx="12" fill="{c1}"/>
    <rect x="104" y="40" width="56" height="56" rx="12" fill="{c2}" opacity="0.85"/>
    <rect x="40" y="104" width="56" height="56" rx="12" fill="{c2}" opacity="0.85"/>
    <rect x="104" y="104" width="56" height="56" rx="12" fill="{ac}"/>
    <circle cx="100" cy="100" r="10" fill="#FFFFFF"/>"""
    # emblem
    return f"""
    <polygon points="100,24 164,62 164,138 100,176 36,138 36,62" fill="none" stroke="{c1}" stroke-width="8" stroke-linejoin="round"/>
    <polygon points="100,48 142,72 142,128 100,152 58,128 58,72" fill="{c2}" opacity="0.22"/>
    <path d="M74 112 L92 128 L128 82" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="100" cy="100" r="4" fill="{ac}"/>"""


def make_logo_primary(keyword: str, ds: dict[str, Any]) -> str:
    p = ds["palette"]
    # 按字符宽度自适应字号与画布，避免长英文/长品牌名溢出
    cjk = sum(1 for ch in keyword if "\u4e00" <= ch <= "\u9fff")
    ascii_chars = len(keyword) - cjk
    font_size = 58
    letter_spacing = 4
    text_w = cjk * font_size + ascii_chars * font_size * 0.62 + max(len(keyword) - 1, 0) * letter_spacing
    avail = 640 - 248 - 40
    if text_w > avail:
        font_size = max(28, int(font_size * avail / text_w))
        letter_spacing = 2
        text_w = cjk * font_size + ascii_chars * font_size * 0.62 + max(len(keyword) - 1, 0) * letter_spacing
    width = max(640, int(248 + text_w + 40))
    line_end = min(width - 40, 250 + max(290, int(text_w)))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 200" width="{width}" height="200" role="img" aria-label="{esc(keyword)} 主标志">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{p['bg']}"/>
      <stop offset="100%" stop-color="#FFFFFF"/>
    </linearGradient>
  </defs>
  <rect width="{width}" height="200" rx="20" fill="url(#bg)"/>
  <g transform="translate(16,0)">{motif_shapes(ds['motif'], p)}</g>
  <text x="248" y="108" font-family="'Noto Sans CJK SC','Source Han Sans SC','PingFang SC','Microsoft YaHei',sans-serif" font-size="{font_size}" font-weight="700" letter-spacing="{letter_spacing}" fill="{p['ink']}">{esc(keyword)}</text>
  <line x1="250" y1="126" x2="{line_end}" y2="126" stroke="{p['accent']}" stroke-width="3"/>
  <text x="250" y="154" font-family="'Noto Sans CJK SC','PingFang SC',sans-serif" font-size="16" letter-spacing="6" fill="{p['primary']}">BRAND · DESIGN · FUTURE</text>
</svg>
"""


def make_logo_icon(keyword: str, ds: dict[str, Any]) -> str:
    p = ds["palette"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200" role="img" aria-label="{esc(keyword)} 图形标志">
  <rect width="200" height="200" rx="36" fill="{p['primary']}"/>
  <g transform="translate(0,0)">{motif_shapes(ds['motif'], {'primary': '#FFFFFF', 'secondary': p['accent'], 'accent': p['secondary']})}</g>
</svg>
"""


def make_logo_mono(keyword: str, ds: dict[str, Any]) -> str:
    """黑白单色标：符合商标图样常要求的黑白稿，便于后续指定颜色保护"""
    black = "#111111"
    cjk = sum(1 for ch in keyword if "\u4e00" <= ch <= "\u9fff")
    ascii_chars = len(keyword) - cjk
    font_size = 58
    letter_spacing = 4
    text_w = cjk * font_size + ascii_chars * font_size * 0.62 + max(len(keyword) - 1, 0) * letter_spacing
    avail = 640 - 248 - 40
    if text_w > avail:
        font_size = max(28, int(font_size * avail / text_w))
        letter_spacing = 2
        text_w = cjk * font_size + ascii_chars * font_size * 0.62 + max(len(keyword) - 1, 0) * letter_spacing
    width = max(640, int(248 + text_w + 40))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 200" width="{width}" height="200" role="img" aria-label="{esc(keyword)} 黑白单色标志">
  <rect width="{width}" height="200" fill="#FFFFFF"/>
  <g transform="translate(16,0)">{motif_shapes(ds['motif'], {'primary': black, 'secondary': black, 'accent': black})}</g>
  <text x="248" y="112" font-family="'Noto Sans CJK SC','Source Han Sans SC','PingFang SC',sans-serif" font-size="{font_size}" font-weight="700" letter-spacing="{letter_spacing}" fill="{black}">{esc(keyword)}</text>
</svg>
"""


def motif_anim(motif: str) -> str:
    """按构图母题返回 SMIL 动画片段（绕 200×200 画布中心运动，无外部依赖）。"""
    if motif == "orbit":
        return ('<animateTransform attributeName="transform" type="rotate" '
                'from="0 100 100" to="360 100 100" dur="18s" repeatCount="indefinite"/>')
    if motif == "wave":
        return ('<animateTransform attributeName="transform" type="translate" '
                'values="0 0; 0 -6; 0 0" dur="3.4s" repeatCount="indefinite"/>')
    if motif == "leaf":
        return ('<animateTransform attributeName="transform" type="rotate" '
                'values="0 100 100; 4 100 100; 0 100 100; -4 100 100; 0 100 100" '
                'dur="5s" repeatCount="indefinite"/>')
    if motif == "emblem":
        return ('<animateTransform attributeName="transform" type="rotate" '
                'values="0 100 100; 3 100 100; 0 100 100; -3 100 100; 0 100 100" '
                'dur="6s" repeatCount="indefinite"/>')
    # prism / grid
    return ('<animateTransform attributeName="transform" type="rotate" '
            'values="0 100 100; 5 100 100; 0 100 100; -5 100 100; 0 100 100" '
            'dur="5.5s" repeatCount="indefinite"/>')


def _text_metrics(keyword: str) -> tuple[int, int, int, int]:
    """返回 (font_size, letter_spacing, text_w, width)，供主标与单色标复用。"""
    cjk = sum(1 for ch in keyword if "\u4e00" <= ch <= "\u9fff")
    ascii_chars = len(keyword) - cjk
    font_size = 58
    letter_spacing = 4
    text_w = cjk * font_size + ascii_chars * font_size * 0.62 + max(len(keyword) - 1, 0) * letter_spacing
    avail = 640 - 248 - 40
    if text_w > avail:
        font_size = max(28, int(font_size * avail / text_w))
        letter_spacing = 2
        text_w = cjk * font_size + ascii_chars * font_size * 0.62 + max(len(keyword) - 1, 0) * letter_spacing
    width = max(640, int(248 + text_w + 40))
    return font_size, letter_spacing, text_w, width


def make_logo_animated(keyword: str, ds: dict[str, Any]) -> str:
    """横版主标动效：母题持续运动 + 字标淡入上浮 + 装饰线延展 + 副标题渐显。"""
    p = ds["palette"]
    font_size, letter_spacing, text_w, width = _text_metrics(keyword)
    line_end = min(width - 40, 250 + max(290, int(text_w)))
    line_len = line_end - 250
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 200" width="{width}" height="200" role="img" aria-label="{esc(keyword)} 动态主标志">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{p['bg']}">
        <animate attributeName="stop-color" values="{p['bg']};#FFFFFF;{p['bg']}" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#FFFFFF"/>
    </linearGradient>
  </defs>
  <rect width="{width}" height="200" rx="20" fill="url(#bg)"/>
  <g transform="translate(16,0)"><g>{motif_shapes(ds['motif'], p)}{motif_anim(ds['motif'])}</g></g>
  <text x="248" y="108" font-family="'Noto Sans CJK SC','Source Han Sans SC','PingFang SC','Microsoft YaHei',sans-serif" font-size="{font_size}" font-weight="700" letter-spacing="{letter_spacing}" fill="{p['ink']}" opacity="0">
    {esc(keyword)}
    <animate attributeName="opacity" from="0" to="1" dur="0.9s" begin="0.15s" fill="freeze"/>
    <animateTransform attributeName="transform" type="translate" from="0 14" to="0 0" dur="0.9s" begin="0.15s" fill="freeze"/>
  </text>
  <line x1="250" y1="126" x2="{line_end}" y2="126" stroke="{p['accent']}" stroke-width="3" stroke-dasharray="{line_len}" stroke-dashoffset="{line_len}">
    <animate attributeName="stroke-dashoffset" from="{line_len}" to="0" dur="1.1s" begin="0.35s" fill="freeze"/>
  </line>
  <text x="250" y="154" font-family="'Noto Sans CJK SC','PingFang SC',sans-serif" font-size="16" letter-spacing="6" fill="{p['primary']}" opacity="0">BRAND · DESIGN · FUTURE
    <animate attributeName="opacity" from="0" to="1" dur="0.9s" begin="0.75s" fill="freeze"/>
  </text>
</svg>
"""


def make_logo_icon_animated(keyword: str, ds: dict[str, Any]) -> str:
    """方形图形标动效：底色呼吸 + 母题持续运动 + 中心点缀脉冲。"""
    p = ds["palette"]
    c1, c2, ac = p["primary"], p["accent"], p["secondary"]
    shades = f"{c1};{p['secondary']};{c1}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200" role="img" aria-label="{esc(keyword)} 动态图形标志">
  <rect width="200" height="200" rx="36" fill="{c1}">
    <animate attributeName="fill" values="{shades}" dur="6s" repeatCount="indefinite"/>
  </rect>
  <g>{motif_shapes(ds['motif'], {'primary': '#FFFFFF', 'secondary': ac, 'accent': c2})}{motif_anim(ds['motif'])}</g>
  <circle cx="100" cy="100" r="3" fill="{c2}" opacity="0">
    <animate attributeName="r" values="3;9;3" dur="3s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;0.55;0" dur="3s" repeatCount="indefinite"/>
  </circle>
</svg>
"""


def make_logo_spec(keyword: str, ds: dict[str, Any]) -> str:
    p = ds["palette"]
    return f"""# {keyword} · Logo 设计规范

> 由 brand-kit-studio 基于关键字「{keyword}」程序化生成，可作为初稿交设计师深化后用于商标图样申报。

## 设计概念
- **构图母题**：{ds['motif']}（{ {'orbit':'轨道与连接','prism':'棱镜与聚焦','wave':'流动与共生','leaf':'生长与自然','grid':'秩序与模块','emblem':'徽章与信赖'}[ds['motif']] }）
- **配色方案**：{p['name']}
- **确定性种子**：`{ds['seed']}`（同一关键字重复生成结果一致）

## 标准色值
| 用途 | 色值 | 说明 |
|---|---|---|
| 主色 Primary | `{p['primary']}` | 品牌识别主色 |
| 辅色 Secondary | `{p['secondary']}` | 图形与辅助元素 |
| 点缀色 Accent | `{p['accent']}` | 强调与 CTA |
| 文字色 Ink | `{p['ink']}` | 正文与字标 |
| 背景色 Background | `{p['bg']}` | 浅色底 |

## 交付文件
| 文件 | 用途 |
|---|---|
| `logo-primary.svg` | 横版主标（静态），用于官网、PPT、物料抬头 |
| `logo-icon.svg` | 方形图形标（静态），用于 App 图标、头像、周边 |
| `logo-monochrome.svg` | 黑白单色标，用于**商标黑白图样申报**、印刷单色场景 |
| `logo-primary-animated.svg` | 横版主标**动态版**（SMIL 动画），用于官网首屏、启动页、社媒动图 |
| `logo-icon-animated.svg` | 图形标**动态版**（SMIL 动画），用于加载动画、App 开屏、视频角标 |

## 动态版说明
- 动画采用 SVG 内嵌 **SMIL**（`<animate>` / `<animateTransform>`），**无需 JavaScript、无需外部依赖**，浏览器直接打开或作为 `<img>` 引用即可播放。
- 动效按母题差异化：轨道持续旋转，波浪上下起伏，叶脉/徽章/棱镜轻摆，叠加字标淡入、装饰线延展与中心脉冲。
- **商标申报请使用 `logo-monochrome.svg` 静态黑白稿**；动态版仅作展示，不作为申报图样。
- 如需 GIF / MP4 动图，可用浏览器录制或 `ffmpeg` 对动态 SVG 渲染后转码。

## 使用规范
- **安全留白**：图形标四周留白不小于图形宽度的 1/4。
- **最小尺寸**：横版主标 ≥ 120px 宽；图形标 ≥ 32px。
- **禁止事项**：不得拉伸变形、不得随意更换配色、不得添加阴影或描边。
- **商标提示**：中国商标申请通常提交**黑白图样**可获得更广的颜色保护范围；实际提交前请由设计师或商标代理人核对《类似商品和服务区分表》与《商标审查审理指南》的图样要求。
"""


# ---------------------------------------------------------------------------
# 2. 广告语
# ---------------------------------------------------------------------------

def make_slogan(keyword: str, industry: str, tone: str) -> str:
    tone_map = {
        "高端": ["以匠心，定义{industry}新高度", "{keyword}，让每一刻都值得珍藏", "不止于{industry}，更是一种态度", "置于从容，成于{keyword}"],
        "年轻": ["{keyword}，把喜欢变成日常", "有意思的{industry}，就选{keyword}", "和{keyword}一起，解锁新玩法", "此刻，就要{keyword}"],
        "科技": ["{keyword}，以智能重塑{industry}", "让{industry}更高效，让未来更可及", "用算法与诚意，驱动{keyword}", "连接现在，预见{keyword}"],
        "温暖": ["{keyword}，陪伴每一个平凡日常", "把心意，放进{keyword}", "有{keyword}的地方，就有温度", "慢慢来，{keyword}一直在"],
        "通用": ["{keyword}，让美好触手可及", "选择{keyword}，选择更好的{industry}", "因{keyword}而不同", "{keyword}——专注，只为更好"],
    }
    pool = tone_map.get(tone, tone_map["通用"])
    ind = industry or "生活"
    main = pool[seed_of(keyword + tone) % len(pool)].format(keyword=keyword, industry=ind)
    alt = [
        f"{keyword}，为{ind}注入新灵感",
        f"遇见{keyword}，遇见更好的自己",
        f"品质看得见，{keyword}在身边",
        f"从这一刻起，{keyword}与你同行",
        f"{keyword}：把简单的事做到极致",
        f"不止{ind}，更是{keyword}",
        f"信得过的好{ind}，认准{keyword}",
        f"{keyword}，让每一次选择都笃定",
    ]
    lines = [
        f"# {keyword} · 广告语方案",
        "",
        f"> 定位调性：**{tone}** ｜ 行业场景：**{ind}**",
        "",
        "## 主标语（推荐）",
        f"> **{main}**",
        "",
        "## 备选广告语（按使用场景）",
        "| 编号 | 文案 | 适用场景 |",
        "|---|---|---|",
    ]
    scenes = ["品牌主视觉", "社交媒体", "电商详情", "线下门店", "短视频口播", "海报标题", "包装印刷", "公关传播"]
    for i, a in enumerate(alt, 1):
        lines.append(f"| {i:02d} | {a} | {scenes[(i - 1) % len(scenes)]} |")
    lines += [
        "",
        "## 使用建议",
        "1. 主标语用于品牌长期统一识别，建议注册前做**在先商标近似检索**，避免与已有广告语/商标冲突。",
        "2. 社媒与短视频场景优先使用 8–14 字短句，便于口播与记忆。",
        "3. 若用于商业投放，建议 A/B 测试 2–3 条备选文案后再规模化。",
    ]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# 3. 宣传方式
# ---------------------------------------------------------------------------

def make_promotion(keyword: str, industry: str, tone: str) -> str:
    ind = industry or "目标市场"
    return f"""# {keyword} · 宣传推广方案

> 关键词：**{keyword}** ｜ 行业：**{ind}** ｜ 调性：**{tone}**
> 本方案为可执行的框架初稿，具体预算与排期需结合真实客单价、毛利与渠道数据校准。

## 一、传播定位
- **核心信息**：{keyword} 为{ind}受众提供「{tone}」取向的差异化价值。
- **目标人群**：核心 25–40 岁、具备品质/效率诉求的人群；外延人群围绕兴趣圈层扩散。
- **差异化锚点**：以品牌视觉（见 `01_logo/`）+ 主标语（见 `02_slogan.md`）形成统一记忆点。

## 二、分阶段打法
| 阶段 | 周期 | 目标 | 关键动作 |
|---|---|---|---|
| 冷启动 | 第 1–4 周 | 建立可识别的品牌资产与首批种子用户 | 完成视觉与话术统一；开设官方阵地；铺设 20–50 条真实内容；KOC 体验官招募 |
| 增长期 | 第 2–3 月 | 放大声量、验证转化 | 平台信息流小额测款；垂类达人合作；私域社群与会员机制；节点营销 |
| 沉淀期 | 第 4 月起 | 提升复购与品牌资产 | UGC 内容共创；联名与线下快闪；口碑与案例库；品牌搜索词维护 |

## 三、渠道矩阵
| 渠道类型 | 代表平台 | 内容形式 | 主要指标 |
|---|---|---|---|
| 内容种草 | 小红书 / 抖音 / B站 | 图文测评、短视频、场景化故事 | 曝光量、互动率、收藏率 |
| 搜索承接 | 微信搜一搜 / 百度 / 电商搜索 | 官网、百科、品牌词 SEO | 品牌词搜索量、点击率 |
| 私域运营 | 企业微信 / 社群 / 公众号 | 会员权益、新品通知、用户共创 | 加微率、复购率、NPS |
| 转化闭环 | 电商平台 / 小程序 / 官网 | 详情页、直播、活动页 | 转化率、客单价、ROI |
| 公关背书 | 行业媒体 / 展会 / 奖项 | 新闻稿、专访、案例 | 媒体报道数、背书质量 |

## 四、内容日历（首月示例）
| 周次 | 主题 | 产出 |
|---|---|---|
| W1 | 品牌亮相 | 品牌故事长图 + 主标语海报 + 创始人/主理人出镜 |
| W2 | 价值证明 | 产品/服务细节拆解 + 3 条场景短视频 + 用户证言 |
| W3 | 圈层扩散 | 5–8 位 KOC 体验笔记 + 互动话题 |
| W4 | 转化承接 | 限时权益 + 直播/专场 + 私域沉淀 |

## 五、预算分配建议（可按实际规模等比缩放）
- 内容制作 30% ｜ 达人/KOL 合作 30% ｜ 平台投放 25% ｜ 设计与工具 10% ｜ 机动 5%

## 六、KPI 与复盘
- **声量**：月度曝光、品牌词搜索增长
- **互动**：互动率（建议 ≥ 3%）、收藏/转发
- **转化**：点击率、加微率、成交转化率、获客成本（CAC）
- **资产**：私域用户数、复购率、UGC 数量
- 每两周做一次渠道 ROI 复盘，保留 ROI 前 2 的渠道，收缩低效投放。

## 七、合规提示
- 广告文案须符合《中华人民共和国广告法》，避免使用「最」「第一」「国家级」等绝对化用语。
- 涉及医疗、食品、金融、教育培训等特殊行业，需另行取得相应资质与广告审查。
- 投放前确认 Logo、字体、图片、音乐的使用授权，字体商用需购买正版授权。
"""


# ---------------------------------------------------------------------------
# 4. 商标申请材料包（整合官方区分表 NCL13-2026 真实数据）
# ---------------------------------------------------------------------------

NICE_DATA = BASE_DIR / "data" / "nice_classes.jsonl"

# 行业关键词 -> 候选尼斯大类（用于无精确字面命中时的兜底建议）
INDUSTRY_CLASS_HINTS: dict[str, list[str]] = {
    "咖啡": ["30", "43", "35"], "茶": ["30", "43", "35"], "餐饮": ["43", "35", "30"],
    "食品": ["30", "29", "35"], "服装": ["25", "35", "18"], "鞋": ["25", "35"],
    "软件": ["09", "42", "35"], "互联网": ["42", "35", "09"], "科技": ["42", "09", "35"],
    "教育": ["41", "42", "35"], "培训": ["41", "35"], "内容": ["41", "35", "09"],
    "美妆": ["03", "35", "44"], "护肤": ["03", "35", "44"], "医疗": ["44", "05", "10"],
    "健康": ["44", "05", "30"], "家居": ["20", "35", "21"], "家具": ["20", "35"],
    "珠宝": ["14", "35"], "金融": ["36", "35", "42"], "地产": ["36", "37", "35"],
    "旅游": ["39", "43", "35"], "物流": ["39", "35"], "汽车": ["12", "37", "35"],
    "母婴": ["25", "28", "35"], "宠物": ["31", "44", "35"], "健身": ["41", "44", "25"],
    "文化": ["41", "35", "16"], "出版": ["16", "41", "35"], "广告": ["35", "41"],
    "农业": ["31", "29", "35"], "环保": ["40", "42", "37"], "建筑": ["37", "42", "35"],
}


def load_nice_data() -> tuple[dict[str, str], dict[str, str], list[dict[str, str]]]:
    """读取 data/nice_classes.jsonl，返回 (classes, groups, items)。"""
    if not NICE_DATA.exists():
        return {}, {}, []
    classes: dict[str, str] = {}
    groups: dict[str, str] = {}
    items: list[dict[str, str]] = []
    with NICE_DATA.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            t = row.get("type")
            if t == "class":
                classes[row["code"]] = row["name"]
            elif t == "group":
                groups[row["code"]] = row["name"]
            elif t == "item":
                items.append({"code": row["code"], "name": row["name"], "parentCode": row.get("parentCode", "")})
    return classes, groups, items


def nice_lookup(text: str, top_n: int = 5) -> list[dict[str, Any]]:
    """按关键词在官方区分表中检索命中项目，按大类聚合返回。"""
    classes, groups, items = load_nice_data()
    if not items:
        return []
    terms = [t.strip() for t in text.replace(",", " ").replace("，", " ").split() if t.strip()]
    # 中文二元组扩展：提高「精品咖啡」命中「咖啡」等子串的概率
    expanded: list[str] = []
    for term in terms:
        expanded.append(term)
        if any("\u4e00" <= ch <= "\u9fff" for ch in term):
            for n in (2, 3):
                for i in range(len(term) - n + 1):
                    sub = term[i:i + n]
                    if sub not in expanded:
                        expanded.append(sub)
    # 行业词兜底
    for key, codes in INDUSTRY_CLASS_HINTS.items():
        if key in text and key not in expanded:
            expanded.append(key)

    hits_by_class: dict[str, list[dict[str, str]]] = {}
    for it in items:
        name = it["name"]
        matched = [t for t in expanded if t and t in name]
        if matched:
            cls = it["parentCode"][:2] if it["parentCode"] else it["code"][:2]
            score = max(len(t) for t in matched)
            hits_by_class.setdefault(cls, []).append({"code": it["code"], "name": name, "score": score, "group": it["parentCode"]})

    # 行业兜底补足
    for key, codes in INDUSTRY_CLASS_HINTS.items():
        if key in text:
            for cls in codes:
                hits_by_class.setdefault(cls, [])

    ranked = sorted(
        hits_by_class.items(),
        key=lambda kv: (len(kv[1]), sum(x.get("score", 0) for x in kv[1])),
        reverse=True,
    )[:top_n]

    result = []
    for cls, hits in ranked:
        samples = sorted(hits, key=lambda x: (-x.get("score", 0), x["code"]))[:3]
        title = classes.get(cls, "")
        if len(title) > 60:
            title = title[:60] + "…"
        result.append({
            "class": cls,
            "title": title,
            "match_count": len(hits),
            "samples": [{"code": s["code"], "name": s["name"], "group": s["group"]} for s in samples],
        })
    return result


def make_trademark(keyword: str, industry: str) -> str:
    ind = industry or "实际经营业务"
    lookups = nice_lookup(ind) if industry.strip() else []
    if lookups:
        table = "\n".join(
            f"| 第 {r['class']} 类 | {r['title']} | {r['match_count']} | "
            + "；".join(f"`{s['code']}` {s['name']}" for s in r["samples"])
            + " |"
            for r in lookups
        )
        nice_section = f"""
### 官方区分表检索结果（NCL13-2026）

> 以下条目来自整合的开源数据 `data/nice_classes.jsonl`（中国《类似商品和服务区分表》NCL13-2026，
> MIT 许可，源自 `roy-tian/cn-trademarks`），按「{ind}」关键词自动匹配生成，供缩小选类范围参考。
> **自动匹配仅为辅助，正式选类必须由代理人结合官方全文与类似群交叉检索确认。**

| 候选大类 | 类别标题（节选） | 命中条目数 | 命中商品/服务项目示例（编号 + 名称） |
|---|---|---:|---|
{table}
"""
    else:
        nice_section = (
            "\n### 官方区分表检索结果（NCL13-2026）\n\n"
            "> 未指定 `--industry` 行业参数，已跳过自动选类检索以避免误匹配。\n"
            "> 运行时加上 `--industry <行业>`（如 `--industry 精品咖啡`）即可按官方区分表"
            "自动匹配候选大类、类似群与项目编号。\n"
        )

    return f"""# {keyword} · 商标注册申请材料包

> **重要声明**：本文档为申请前的**材料准备与流程指引**，不构成法律意见，也不等于已完成商标申请。
> 中国商标注册须由适格主体通过「中国商标网 · 商标网上服务系统」（sbj.cnipa.gov.cn）提交，
> 涉及在先权利检索、近似判断与类别选择，建议委托备案商标代理机构复核。

## 一、拟申请商标
| 项目 | 内容 |
|---|---|
| 商标名称 / 文字 | {keyword} |
| 商标图样 | 见 `01_logo/logo-monochrome.svg`（黑白稿）及 `logo-primary.svg`（彩色稿） |
| 商标类型 | 文字商标 / 图形商标 / 文字+图形组合（建议**分别申请**文字与组合，扩大保护） |
| 申请人 | 需填写营业执照或个体工商户/自然人主体信息（与经营范围一致） |

## 二、尼斯分类建议（第 13 版，需按实际业务核定）
> 以下为常见候选，**不是最终类别**；一味多报会增加费用且可能被要求补正，应以核心业务为准。

| 候选类别 | 覆盖范围示例 | 适用判断 |
|---|---|---|
| 第 35 类 | 广告、商业管理、替他人推销、线上零售 | 电商/零售/服务品牌通常必选 |
| 第 41 类 | 教育培训、文娱活动、内容制作 | 课程/内容/活动类业务 |
| 第 42 类 | 软件即服务 SaaS、技术咨询、网站服务 | 软件/互联网/技术类 |
| 第 43 类 | 餐饮服务、咖啡馆、茶馆 | 餐饮门店 |
| 第 30 类 | 咖啡、茶、糕点、调味品 | 食品饮料产品 |
| 第 25 类 | 服装、鞋、帽 | 服饰类 |
| 第 9 类 | 可下载软件、App、电子设备 | 软件产品/硬件 |

针对「{ind}」，建议优先核定 **1 个核心类别 + 2–3 个关联防御类别**。
{nice_section}
## 三、申请前必做：近似检索清单
1. 在中国商标网「商标近似查询」按**文字 + 图形要素**检索 {keyword} 在拟报类别的在先商标。
2. 检索同音、近形、含 {keyword} 的引证商标，评估驳回复审风险。
3. 同步检索企业名称、域名、社交媒体账号是否已被占用，保证「品牌四位一体」。
4. 检索结果建议留存截图，作为后续答辩与维权证据。

## 四、申请材料清单
- [ ] 申请人主体资格证明（企业营业执照 / 个体工商户执照 / 身份证）
- [ ] 商标图样（清晰 JPG/SVG，黑白稿 + 彩色稿，规格符合官方要求）
- [ ] 《商标注册申请书》（在线填写，指定类别与商品/服务项目）
- [ ] 委托代理的，另附《商标代理委托书》
- [ ] 若主张优先权，需提交优先权证明文件

## 五、官方流程与时限（参考）
| 环节 | 说明 | 参考时限 |
|---|---|---|
| 提交申请 | 网上服务系统提交并缴费 | 当日 |
| 形式审查 | 材料齐备性核查 | 约 1 个月 |
| 实质审查 | 绝对/相对理由审查 | 约 4–6 个月 |
| 初步审定公告 | 公告期 3 个月，可提异议 | 3 个月 |
| 核准注册 | 下发《商标注册证》 | 公告期满后约 1 个月 |
| 有效期 | 自核准注册日起 10 年，可续展 | 10 年 |

> 官方规费与审查周期以国家知识产权局最新公告为准。

## 六、风险与建议
- **显著性**：过于通用或直接描述产品特点的词可能被认定缺乏显著性；{keyword} 建议结合独创图形增强识别。
- **先申请原则**：中国采用注册在先原则，建议**先提交申请再大规模投放**，避免被抢注。
- **组合策略**：文字商标与图文组合分开申请，使用时可灵活组合且互不牵连。
- **国际保护**：若有出海计划，可另行评估马德里体系或目标国单独申请。
"""


# ---------------------------------------------------------------------------
# 5. 专利申请评估与材料包
# ---------------------------------------------------------------------------

def make_patent(keyword: str, industry: str) -> str:
    ind = industry or "产品/技术"
    return f"""# {keyword} · 专利申请评估与材料包

> **重要声明**：本文档为**可专利性自查与申请材料准备指引**，不构成专利代理或法律意见。
> 专利申请技术方案须真实、完整、可实施；正式提交应通过「专利业务办理系统」（cponline.cnipa.gov.cn）
> 或委托备案专利代理师完成，并做现有技术检索与新颖性评估。

## 一、先判断：该申请哪一类？
| 类型 | 保护对象 | 保护期 | 大致审查周期 | 适用判断 |
|---|---|---|---|---|
| 发明专利 | 产品/方法/用途的技术方案 | 20 年 | 约 1.5–3 年 | 核心技术、算法、工艺、配方 |
| 实用新型 | 产品的形状、构造或其结合 | 10 年 | 约 6–10 个月 | 有确定结构的产品改进 |
| 外观设计 | 产品的整体/局部视觉设计 | 15 年 | 约 4–8 个月 | {keyword} 的包装、造型、UI 界面 |

> 针对「{ind}」：若核心技术是**软件算法/业务方法**，通常需结合技术问题与技术效果撰写，注意《专利法》第 25 条对「智力活动的规则和方法」的排除；若是**硬件结构**优先考虑实用新型；若是**外观/包装/UI**可走外观设计或著作权登记。

## 二、可专利性自查（申请前必答）
1. **新颖性**：全球范围内是否已公开相同或实质相同的技术方案（含论文、产品、专利、公开销售）？
2. **创造性**：相对现有技术是否有突出的实质性特点和显著进步？
3. **实用性**：能否制造或使用并产生积极效果？
4. **客体适格**：是否属于《专利法》保护客体（非纯粹商业规则、非科学发现等）？
5. **公开充分**：说明书是否足以使本领域技术人员实现？

## 三、技术交底书模板（填写后交专利代理师）
```
1. 发明/设计名称：
2. 技术领域：
3. 背景技术（现有方案及其缺陷）：
4. 要解决的技术问题：
5. 技术方案（完整步骤/结构，附附图说明）：
6. 有益效果（相对现有技术的量化改进）：
7. 具体实施方式（至少 1 个可复现实施例）：
8. 附图清单（结构图/流程图/效果图）：
9. 替代方案与变形（用于扩大保护范围）：
10. 发明人名单及贡献说明：
```

## 四、权利要求书撰写指引
- **独立权利要求**：写明必要技术特征，保护范围尽可能宽但不包含现有技术。
- **从属权利要求**：逐层附加技术特征，形成梯队式防御。
- 避免「约」「大概」等不确定用语；结构类写明连接关系，方法类写明步骤顺序。
- 外观设计需提交六面视图/立体图，必要时附简要说明与色彩声明。

## 五、官方流程与时限（参考）
| 环节 | 发明 | 实用新型 / 外观设计 |
|---|---|---|
| 提交申请 | 受理 | 受理 |
| 初步审查 | 约 6–12 个月 | 约 3–6 个月 |
| 公布 | 申请日起满 18 个月 | 不单独公布 |
| 实质审查 | 提出实审请求后约 1–2 年 | 一般无实审（实用新型可出评价报告） |
| 授权登记 | 下发专利证书 | 下发专利证书 |

> 费用减缴、优先审查、PCT 国际申请等政策以国家知识产权局最新规定为准。

## 六、与商标/版权的协同保护
- **品牌名 {keyword}** → 商标保护；**Logo 图形** → 商标 + 美术作品著作权登记；
- **软件代码** → 计算机软件著作权登记；**界面/包装** → 外观设计专利 + 著作权；
- **核心技术** → 发明专利 / 实用新型；**商业秘密** → 保密协议与内控，权衡公开与保密。
- 建议申请前做**技术公开管控**：先提交申请，再对外发布论文、Demo 或参展，避免丧失新颖性。
"""


# ---------------------------------------------------------------------------
# 资产包组装
# ---------------------------------------------------------------------------

def build_assets(keyword: str, industry: str, tone: str, out_root: Path) -> Path:
    ds = design_system(keyword)
    out = out_root / keyword
    (out / "01_logo").mkdir(parents=True, exist_ok=True)

    files: dict[str, str] = {
        "01_logo/logo-primary.svg": make_logo_primary(keyword, ds),
        "01_logo/logo-icon.svg": make_logo_icon(keyword, ds),
        "01_logo/logo-monochrome.svg": make_logo_mono(keyword, ds),
        "01_logo/logo-primary-animated.svg": make_logo_animated(keyword, ds),
        "01_logo/logo-icon-animated.svg": make_logo_icon_animated(keyword, ds),
        "01_logo/LOGO_SPEC.md": make_logo_spec(keyword, ds),
        "02_slogan.md": make_slogan(keyword, industry, tone),
        "03_promotion.md": make_promotion(keyword, industry, tone),
        "04_trademark.md": make_trademark(keyword, industry),
        "05_patent.md": make_patent(keyword, industry),
    }

    readme = f"""# {keyword} · 品牌一条龙资产包

> 由 **brand-kit-studio** 基于关键字「{keyword}」自动生成。
> 生成时间：{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}
> 行业：{industry or '未指定'} ｜ 调性：{tone}

## 交付清单
| 目录 / 文件 | 内容 |
|---|---|
| `01_logo/` | Logo 静态三态 + 动态主标/图形标（SVG 矢量，SMIL 动效）及设计规范 |
| `02_slogan.md` | 主标语 + 8 条分场景备选广告语 |
| `03_promotion.md` | 分阶段宣传推广方案、渠道矩阵、内容日历、预算与 KPI |
| `04_trademark.md` | 商标注册材料包、尼斯分类建议、近似检索清单与官方流程 |
| `05_patent.md` | 专利申请评估、技术交底书模板、权利要求指引与官方流程 |
| `manifest.json` | 机器可读清单（含设计参数与文件索引） |

## 使用顺序建议
1. 先审视 `01_logo/` 与 `02_slogan.md`，确定品牌视觉与核心话术。
2. 用 `03_promotion.md` 规划上市传播，注意广告法合规。
3. **先做商标近似检索并提交申请**，投放前锁定权利；参考 `04_trademark.md`。
4. 技术/外观创新按 `05_patent.md` 评估专利类型，先申请后公开。

## 法律与合规声明
本资产包中的商标与专利部分为**材料准备与流程指引**，不构成法律意见，亦未代为向国家知识产权局提交任何申请。
正式申报须由适格主体通过官方渠道办理，并建议咨询备案商标代理人 / 专利代理师。
"""
    files["README.md"] = readme

    manifest = {
        "keyword": keyword,
        "industry": industry,
        "tone": tone,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "palette": ds["palette"],
        "motif": ds["motif"],
        "seed": ds["seed"],
        "files": sorted(files.keys()),
    }
    files["manifest.json"] = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"

    for rel, content in files.items():
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    return out


# ---------------------------------------------------------------------------
# GitHub 提交（Contents API，支持新建仓库与自动建目录）
# ---------------------------------------------------------------------------

def load_token(explicit: str | None = None) -> str:
    if explicit:
        return explicit
    if os.environ.get("GITHUB_TOKEN"):
        return os.environ["GITHUB_TOKEN"]
    cred = Path.home() / ".git-credentials"
    if cred.exists():
        for line in cred.read_text(encoding="utf-8").splitlines():
            if "github.com" in line and "://" in line and "@" in line:
                auth = line.split("://", 1)[1].rsplit("@", 1)[0]
                if ":" in auth:
                    _, pwd = auth.split(":", 1)
                    if pwd.startswith("gho_") or pwd.startswith("ghp_") or pwd.startswith("github_pat_"):
                        return pwd
    raise RuntimeError("未找到 GitHub 令牌：请设置 GITHUB_TOKEN 或传入 --token")


def encode_api_path(path: str) -> str:
    """对 API 路径中的非 ASCII 段（如中文目录名）做百分号编码，保留结构与查询串。"""
    if "?" in path:
        route, query = path.split("?", 1)
        query = "?" + query
    else:
        route, query = path, ""
    return "/".join(urllib.parse.quote(seg, safe="") for seg in route.split("/")) + query


def gh_api(method: str, path: str, token: str, body: dict[str, Any] | None = None) -> Any:
    url = "https://api.github.com" + encode_api_path(path)
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": "Bearer " + token,
        "User-Agent": "brand-kit-studio",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        msg = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub API {method} {path} 失败（HTTP {e.code}）：{msg[:400]}") from e


def ensure_repo(owner: str, repo: str, token: str) -> None:
    """确保目标仓库存在；新建时默认私有，已存在的公开仓库允许提交并给出提示。"""
    try:
        info = gh_api("GET", f"/repos/{owner}/{repo}", token)
        if info.get("private") is not True:
            print(f"[github] 目标仓库 {owner}/{repo} 为公开仓库，提交内容将公开可见")
    except RuntimeError as e:
        if "HTTP 404" not in str(e):
            raise
        gh_api(
            "POST",
            "/user/repos",
            token,
            {
                "name": repo,
                "private": True,
                "description": "关键词驱动的品牌一条龙资产库：Logo / 广告语 / 宣传方案 / 商标与专利申请材料",
                "auto_init": True,
            },
        )
        print(f"[github] 已创建私人仓库 {owner}/{repo}")


def get_file_sha(owner: str, repo: str, path: str, branch: str, token: str) -> str | None:
    try:
        info = gh_api(
            "GET",
            f"/repos/{owner}/{repo}/contents/{path}?ref={branch}",
            token,
        )
        return info.get("sha")
    except RuntimeError as e:
        if "HTTP 404" in str(e):
            return None
        raise


def publish_assets(
    asset_dir: Path,
    dest_prefix: str,
    owner: str,
    repo: str,
    branch: str,
    token: str,
    include_toolkit: bool = True,
) -> int:
    ensure_repo(owner, repo, token)
    payloads: list[tuple[str, Path]] = []

    if include_toolkit:
        for p in sorted(BASE_DIR.rglob("*")):
            if not p.is_file():
                continue
            if "__pycache__" in p.parts or p.name.endswith(".pyc"):
                continue
            rel = p.relative_to(BASE_DIR).as_posix()
            payloads.append((rel, p))

    for p in sorted(asset_dir.rglob("*")):
        if not p.is_file():
            continue
        rel = (Path(dest_prefix) / p.relative_to(asset_dir)).as_posix()
        payloads.append((rel, p))

    # 去重（保留最后一次）
    dedup: dict[str, Path] = {rel: p for rel, p in payloads}
    count = 0
    for rel, path in sorted(dedup.items()):
        content = base64.b64encode(path.read_bytes()).decode("ascii")
        sha = get_file_sha(owner, repo, rel, branch, token)
        body: dict[str, Any] = {
            "message": f"chore(brand-kit): update {rel}",
            "content": content,
            "branch": branch,
        }
        if sha:
            body["sha"] = sha
        gh_api("PUT", f"/repos/{owner}/{repo}/contents/{rel}", token, body)
        count += 1
        print(f"[github] 已提交 {rel}")
    return count


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="brand_kit.py",
        description="关键词驱动的品牌一条龙资产生成器（Logo / 广告语 / 宣传 / 商标 / 专利）",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    def add_common(p: argparse.ArgumentParser) -> None:
        p.add_argument("keyword", help="品牌关键字，例如：星澜")
        p.add_argument("--industry", default="", help="行业/业务场景，例如：精品咖啡")
        p.add_argument("--tone", default="通用", choices=["通用", "高端", "年轻", "科技", "温暖"], help="品牌调性")
        p.add_argument("--out", default=str(BASE_DIR / "outputs"), help="本地输出根目录")

    p_gen = sub.add_parser("generate", help="生成完整品牌资产包到本地")
    add_common(p_gen)

    p_pub = sub.add_parser("publish", help="将资产包（及工具包）提交到 GitHub 私人仓库")
    add_common(p_pub)
    p_pub.add_argument("--owner", default=DEFAULT_OWNER)
    p_pub.add_argument("--repo", default=DEFAULT_REPO)
    p_pub.add_argument("--branch", default="main")
    p_pub.add_argument("--token", default=None, help="GitHub 令牌（默认读取环境变量或 ~/.git-credentials）")
    p_pub.add_argument("--no-toolkit", action="store_true", help="仅提交资产包，不提交工具包代码")

    p_run = sub.add_parser("run", help="一键：生成 + 提交到私人仓库")
    add_common(p_run)
    p_run.add_argument("--owner", default=DEFAULT_OWNER)
    p_run.add_argument("--repo", default=DEFAULT_REPO)
    p_run.add_argument("--branch", default="main")
    p_run.add_argument("--token", default=None)
    p_run.add_argument("--no-toolkit", action="store_true")

    args = parser.parse_args(argv)
    out = build_assets(args.keyword, args.industry, args.tone, Path(args.out))
    print(f"[generate] 已生成资产包：{out}")

    if args.command in ("publish", "run"):
        token = load_token(args.token)
        n = publish_assets(
            asset_dir=out,
            dest_prefix=f"outputs/{args.keyword}",
            owner=args.owner,
            repo=args.repo,
            branch=args.branch,
            token=token,
            include_toolkit=not args.no_toolkit,
        )
        print(f"[publish] 完成，共提交 {n} 个文件到 https://github.com/{args.owner}/{args.repo}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
