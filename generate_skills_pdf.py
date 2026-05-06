#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate WorkBuddy Skills Panorama PDF"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ── Register Chinese font ──
FONT_DIR = "/System/Library/Fonts"
FONT_NAME = "PingFangSC"
POSSIBLE_FONTS = [
    ("PingFangSC-Regular", "/System/Library/Fonts/PingFang.ttc"),
    ("STHeiti", "/System/Library/Fonts/STHeiti Medium.ttc"),
    ("SongtiSC", "/System/Library/Fonts/Songti.ttc"),
]

font_registered = False
for fname, fpath in POSSIBLE_FONTS:
    if os.path.exists(fpath):
        try:
            pdfmetrics.registerFont(TTFont(fname, fpath, subfontIndex=0))
            FONT_NAME = fname
            font_registered = True
            break
        except Exception:
            continue

if not font_registered:
    # Fallback: use Helvetica
    FONT_NAME = "Helvetica"

# ── Colors ──
C_PRIMARY = HexColor("#1a1a2e")
C_ACCENT = HexColor("#e94560")
C_SECONDARY = HexColor("#0f3460")
C_BG_LIGHT = HexColor("#f5f5f5")
C_BG_HEADER = HexColor("#1a1a2e")
C_TEXT = HexColor("#333333")
C_TEXT_LIGHT = HexColor("#666666")
C_LINK = HexColor("#0f3460")
C_BORDER = HexColor("#dddddd")
C_FINANCE = HexColor("#e94560")
C_AGENT = HexColor("#6c5ce7")
C_FRONTEND = HexColor("#00b894")
C_DOC = HexColor("#fdcb6e")
C_AUTO = HexColor("#0984e3")
C_RESEARCH = HexColor("#e17055")
C_SOCIAL = HexColor("#fd79a8")
C_DEV = HexColor("#00cec9")

# ── Styles ──
styles = getSampleStyleSheet()

def make_style(name, parent='Normal', **kw):
    base = styles[parent]
    kw.setdefault('fontName', FONT_NAME)
    return ParagraphStyle(name, parent=base, **kw)

s_title = make_style('Title2', fontSize=28, leading=36, textColor=C_PRIMARY,
                      alignment=TA_CENTER, spaceAfter=6*mm)
s_subtitle = make_style('Sub2', fontSize=12, leading=18, textColor=C_TEXT_LIGHT,
                         alignment=TA_CENTER, spaceAfter=12*mm)
s_h1 = make_style('H1_2', fontSize=18, leading=26, textColor=C_PRIMARY,
                   spaceBefore=10*mm, spaceAfter=4*mm)
s_h2 = make_style('H2_2', fontSize=13, leading=20, textColor=C_SECONDARY,
                   spaceBefore=6*mm, spaceAfter=3*mm)
s_body = make_style('Body2', fontSize=9.5, leading=15, textColor=C_TEXT)
s_small = make_style('Small2', fontSize=8.5, leading=13, textColor=C_TEXT_LIGHT)
s_combo = make_style('Combo2', fontSize=9.5, leading=15, textColor=C_TEXT,
                      leftIndent=8*mm, bulletIndent=0)
s_table_header = make_style('TH2', fontSize=9, leading=14, textColor=white,
                             fontName=FONT_NAME, alignment=TA_CENTER)
s_table_cell = make_style('TC2', fontSize=8.5, leading=13, textColor=C_TEXT)
s_table_cell_name = make_style('TCN2', fontSize=8.5, leading=13, textColor=C_SECONDARY,
                                fontName=FONT_NAME)
s_footer = make_style('Footer2', fontSize=7, leading=10, textColor=C_TEXT_LIGHT,
                       alignment=TA_CENTER)

# ── Data ──
SECTIONS = [
    {
        "icon": "📊",
        "title": "金融·投资·交易",
        "color": C_FINANCE,
        "skills": [
            ("trading-analysis", "多角色辩论式交易智能体，11个Agent并行，输出BUY/SELL/HOLD"),
            ("btc-trading-strategy", "BTC专属，Paul Wei区间金字塔+EMA策略，回测+仓位管理"),
            ("stock-analyzer", "全球股票综合分析（A股/港股/美股），基本面+资金面+新闻面"),
            ("futuapi", "富途OpenAPI，行情+交易+期权，可直接下单"),
            ("neodata-financial-search", "自然语言金融数据搜索，财报/资金流向/研报"),
            ("mx-financial / mx-data", "东方财富妙想API，A股行情+财务数据"),
            ("earnings-tracker", "AI财报追踪器，自动扫描财报日历推送"),
        ],
        "combos": [
            ("完整交易决策流", "stock-analyzer 初筛 → trading-analysis 深度多空辩论 → futuapi 执行下单"),
            ("BTC专属流", "btc-trading-strategy 回测+信号 → trading-analysis 交叉验证 → 手动/自动执行"),
        ]
    },
    {
        "icon": "🤖",
        "title": "Agent 能力增强",
        "color": C_AGENT,
        "skills": [
            ("agent-team-orchestration", "多Agent团队协作，任务生命周期管理"),
            ("agent-spec-authoring", "BDD契约文件，规范Agent输入输出"),
            ("agent-spec-tool-first", "契约驱动AI编码，TDD风格"),
            ("skill-creator", "创建新skill的引导工具"),
            ("find-skills", "发现并安装新skill"),
            ("skills-security-check", "Skill安全审计（腾讯云鼎）"),
            ("skill-scanner", "Skill安全扫描（腾讯朱雀），100%本地分析"),
        ],
        "combos": [
            ("复杂系统开发", "agent-team-orchestration 拆分任务 → 多子Agent并行 → agent-spec-authoring 验收"),
        ]
    },
    {
        "icon": "🎨",
        "title": "前端·UI·设计",
        "color": C_FRONTEND,
        "skills": [
            ("frontend-design", "高端定制感，避免千篇一律AI审美"),
            ("design-taste-frontend", "Senior UI/UX，强制硬件加速，反泛型设计"),
            ("gpt-taste", "Awwwards级，GSAP动效，强烈视觉冲击"),
            ("image-taste-frontend", "先生成设计参考图再写代码，设计驱动"),
            ("minimalist-ui", "Notion/Linear风格，干净editorial"),
            ("industrial-brutalist-ui", "工业蛮荒风，数据仪表盘适用"),
            ("high-end-visual-design", "$150k+ agency级别设计规范"),
            ("stitch-design-taste", "Google Stitch设计系统"),
            ("awesome-design-md", "54个真实产品DESIGN.md参考库"),
            ("brand-guidelines", "Anthropic官方品牌规范"),
        ],
        "combos": [
            ("小程序开发", "wechat-miniprogram + minimalist-ui / design-taste-frontend"),
            ("量化仪表盘", "industrial-brutalist-ui + kpi-dashboard-design + data-storytelling"),
        ]
    },
    {
        "icon": "📄",
        "title": "文档·Office 套件",
        "color": C_DOC,
        "skills": [
            ("pdf / pdfkit-py", "PDF读取/编辑/合并/拆分/OCR/加密"),
            ("docx / minimax-docx", "Word文档创建/编辑/格式化"),
            ("xlsx", "Excel/CSV创建/编辑/数据分析"),
            ("pptx / pptx-generator", "PPT创建/编辑/生成"),
            ("openai-whisper / whisper-api", "语音转文字（本地/API）"),
            ("openai-image-gen", "OpenAI图像批量生成"),
        ],
        "combos": [
            ("研报自动生成", "trading-analysis 分析 → docx 生成Word研报 → pdf 转PDF分发"),
            ("会议纪要流转", "openai-whisper 转录 → docx 整理 → 分发"),
        ]
    },
    {
        "icon": "🌐",
        "title": "浏览器·自动化·数据获取",
        "color": C_AUTO,
        "skills": [
            ("Browser Automation", "agent-browser，网页交互/截图/表单/数据提取"),
            ("playwright-cli", "浏览器自动化测试"),
            ("browser-use", "browser-use CLI，多会话/隧道"),
            ("ctrip-wendao", "携程旅行预订"),
            ("flyai", "飞猪机票酒店搜索"),
            ("12306", "高铁票查询"),
        ],
        "combos": []
    },
    {
        "icon": "🔍",
        "title": "研究·信息获取",
        "color": C_RESEARCH,
        "skills": [
            ("deep-research", "结构化深度研究，human-in-the-loop"),
            ("arxiv-reader / watcher", "ArXiv论文阅读/追踪"),
            ("github-trending-cn", "GitHub热门项目监控"),
            ("wechat-article-search", "微信公众号文章搜索"),
            ("tencent-news", "7x24新闻资讯"),
            ("news-summary", "国际RSS新闻+语音播报"),
            ("macro-monitor", "宏观数据监控，每天22:00自动推送"),
        ],
        "combos": [
            ("深度课题研究", "deep-research outline → research-deep 并行调研 → research-report 汇总报告"),
        ]
    },
    {
        "icon": "📱",
        "title": "社交·内容·营销",
        "color": C_SOCIAL,
        "skills": [
            ("xiaohongshu", "小红书自动发布/搜索/互动"),
            ("xurl", "Twitter深度研究，痛点提取"),
            ("content-repurposer", "长内容转多平台snippets"),
            ("social-content", "社媒内容创建（LinkedIn/Twitter/Instagram）"),
            ("marketing-skills", "23个营销playbook合集"),
            ("vc-review", "VC视角创业想法评审"),
            ("startup-fundraising", "融资全流程助手"),
            ("idea-validator", "创业想法验证（Hexa PCV方法论）"),
            ("humanizer", "去除AI写作痕迹，更自然"),
        ],
        "combos": [
            ("内容矩阵分发", "写一篇长文 → content-repurposer → 同时生成小红书/xurl/LinkedIn版本"),
        ]
    },
    {
        "icon": "🛠️",
        "title": "开发·工具",
        "color": C_DEV,
        "skills": [
            ("wechat-miniprogram", "微信小程序开发框架"),
            ("github", "gh CLI，issue/PR/CI管理"),
            ("mcporter", "MCP服务器管理和调用"),
            ("lark-unified", "飞书全套CLI（消息/文档/表格/日历）"),
            ("jinshuju", "金数据表单平台"),
            ("oracle", "第二模型review，调试/重构/设计校验"),
            ("install-futu-opend", "富途OpenD安装助手"),
            ("fintech-engineer", "金融科技系统专家"),
        ],
        "combos": []
    },
]

PROJECT_COMBOS = [
    {
        "title": "A股量化选股系统",
        "steps": [
            "futuapi / mx-financial → 获取行情数据",
            "本地LightGBM训练（27特征+6情绪特征）",
            "trading-analysis → 信号验证",
            "futuapi → 自动下单执行",
        ]
    },
    {
        "title": "BTC交易系统",
        "steps": [
            "btc-trading-strategy → EMA/ATR/RSI信号+回测",
            "trading-analysis → 多角色交叉验证",
            "OKX API（需配MCP）→ 执行下单",
        ]
    },
    {
        "title": "茶饮/物业小程序",
        "steps": [
            "wechat-miniprogram → 小程序框架",
            "design-taste-frontend → 高质量UI",
            "lark-unified → 飞书集成（订单通知/客服）",
        ]
    },
    {
        "title": "每日自动化信息流",
        "steps": [
            "macro-monitor → 每天22:00推送宏观数据",
            "earnings-tracker → 财报日历提醒",
            "github-trending-cn → 开源动态周报",
            "news-summary → 早间新闻播报",
        ]
    },
]


def build_pdf():
    output_path = "/Users/christina_amoy/WorkBuddy/skills/WorkBuddy_Skills_Panorama.pdf"
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=18*mm, rightMargin=18*mm,
        topMargin=20*mm, bottomMargin=18*mm,
    )

    story = []

    # ── Cover ──
    story.append(Spacer(1, 40*mm))
    story.append(Paragraph("WorkBuddy Skills", s_title))
    story.append(Paragraph("全景图 + 组合玩法", make_style('sub2b', fontSize=20, leading=28,
                              textColor=C_ACCENT, alignment=TA_CENTER, spaceAfter=8*mm)))
    story.append(Spacer(1, 6*mm))
    story.append(Paragraph("100+ Skills / 8 大类 / 可组合联动", s_subtitle))
    story.append(Spacer(1, 4*mm))

    # Decorative line
    story.append(HRFlowable(width="60%", thickness=2, color=C_ACCENT,
                             spaceAfter=6*mm, spaceBefore=4*mm, hAlign='CENTER'))

    story.append(Paragraph("为 Christina Amoy 整理 | 智衡出品", make_style('credit',
                              fontSize=10, leading=14, textColor=C_TEXT_LIGHT, alignment=TA_CENTER)))
    story.append(PageBreak())

    # ── Category Sections ──
    for sec in SECTIONS:
        # Section header
        header_text = f'{sec["icon"]}  {sec["title"]}'
        story.append(Paragraph(header_text, make_style('sh', fontSize=16, leading=24,
                          textColor=sec["color"], spaceBefore=8*mm, spaceAfter=4*mm)))
        story.append(HRFlowable(width="100%", thickness=1.5, color=sec["color"],
                                 spaceAfter=4*mm, hAlign='LEFT'))

        # Skills table
        table_data = [[
            Paragraph("<b>Skill</b>", s_table_header),
            Paragraph("<b>用途</b>", s_table_header),
        ]]
        for name, desc in sec["skills"]:
            table_data.append([
                Paragraph(name, s_table_cell_name),
                Paragraph(desc, s_table_cell),
            ])

        col_widths = [55*mm, 105*mm]
        t = Table(table_data, colWidths=col_widths, repeatRows=1)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), sec["color"]),
            ('TEXTCOLOR', (0, 0), (-1, 0), white),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('BACKGROUND', (0, 1), (-1, -1), white),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, C_BG_LIGHT]),
            ('GRID', (0, 0), (-1, -1), 0.5, C_BORDER),
            ('TOPPADDING', (0, 0), (-1, -1), 4),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
            ('LEFTPADDING', (0, 0), (-1, -1), 6),
            ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ]))
        story.append(t)

        # Combos
        if sec["combos"]:
            story.append(Spacer(1, 3*mm))
            story.append(Paragraph("💡 组合建议", make_style('cb', fontSize=11, leading=18,
                              textColor=C_SECONDARY, spaceAfter=2*mm)))
            for combo_name, combo_desc in sec["combos"]:
                story.append(Paragraph(
                    f'<b>{combo_name}</b>：{combo_desc}', s_combo))
            story.append(Spacer(1, 4*mm))

    # ── Project Combos ──
    story.append(PageBreak())
    story.append(Paragraph("🎯 针对当前项目的推荐组合", make_style('proj_h', fontSize=18, leading=28,
                      textColor=C_PRIMARY, spaceAfter=6*mm)))
    story.append(HRFlowable(width="100%", thickness=2, color=C_PRIMARY,
                             spaceAfter=6*mm, hAlign='LEFT'))

    for proj in PROJECT_COMBOS:
        # Project title box
        proj_title_data = [[Paragraph(f'<b>{proj["title"]}</b>',
                           make_style('pt', fontSize=12, leading=18, textColor=white, alignment=TA_CENTER))]]
        pt = Table(proj_title_data, colWidths=[160*mm])
        pt.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), C_SECONDARY),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ('ROUNDEDCORNERS', [4, 4, 4, 4]),
        ]))
        story.append(pt)
        story.append(Spacer(1, 2*mm))

        # Steps
        for i, step in enumerate(proj["steps"], 1):
            arrow = "→" if i < len(proj["steps"]) else ""
            step_data = [[
                Paragraph(f'<b>Step {i}</b>', make_style('sn', fontSize=9, leading=14, textColor=white, alignment=TA_CENTER)),
                Paragraph(step, s_table_cell),
            ]]
            st = Table(step_data, colWidths=[18*mm, 142*mm])
            st.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, 0), C_ACCENT),
                ('BACKGROUND', (1, 0), (1, 0), C_BG_LIGHT),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('TOPPADDING', (0, 0), (-1, -1), 5),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
                ('LEFTPADDING', (0, 0), (-1, -1), 6),
                ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                ('GRID', (0, 0), (-1, -1), 0.5, C_BORDER),
            ]))
            story.append(st)
            if i < len(proj["steps"]):
                # Arrow between steps
                arrow_data = [[Paragraph("↓", make_style('ar', fontSize=14, leading=18, textColor=C_ACCENT, alignment=TA_CENTER))]]
                at = Table(arrow_data, colWidths=[160*mm])
                at.setStyle(TableStyle([
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('TOPPADDING', (0, 0), (-1, -1), 1),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 1),
                ]))
                story.append(at)

        story.append(Spacer(1, 8*mm))

    # ── Footer on last page ──
    story.append(Spacer(1, 10*mm))
    story.append(HRFlowable(width="40%", thickness=1, color=C_BORDER,
                             spaceAfter=4*mm, hAlign='CENTER'))
    story.append(Paragraph("智衡 (Zhi Heng) | WorkBuddy Skills Panorama | 2026.05",
                           s_footer))

    # Build
    doc.build(story)
    print(f"PDF generated: {output_path}")
    return output_path

if __name__ == "__main__":
    build_pdf()
