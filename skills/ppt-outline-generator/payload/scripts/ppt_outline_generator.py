#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PPT大纲生成与时间分配工具
功能：根据场景生成PPT结构、计算页数、分配时间、推荐呈现方式
"""

import json
from typing import List, Dict


# 场景模板库
SCENE_TEMPLATES = {
    "年终总结": {
        "name": "年终/年度总结",
        "base_pages": 20,
        "structure": [
            {"section": "开场导入", "pages": 2, "time_ratio": 0.1, "content": ["封面页", "目录页"]},
            {"section": "年度回顾", "pages": 6, "time_ratio": 0.3, "content": ["年度总览", "核心成果展示", "重点项目复盘（多个）", "团队建设"]},
            {"section": "问题分析", "pages": 2, "time_ratio": 0.1, "content": ["存在的问题", "原因分析"]},
            {"section": "明年规划", "pages": 7, "time_ratio": 0.35, "content": ["战略目标", "重点举措", "季度规划", "资源需求"]},
            {"section": "结尾致谢", "pages": 3, "time_ratio": 0.15, "content": ["年度关键词/金句", "总结致谢", "Q&A"]},
        ]
    },
    "项目汇报": {
        "name": "项目进度汇报",
        "base_pages": 15,
        "structure": [
            {"section": "开场导入", "pages": 2, "time_ratio": 0.1, "content": ["封面页", "目录/进度概览"]},
            {"section": "项目背景", "pages": 2, "time_ratio": 0.1, "content": ["项目背景与目标", "项目范围"]},
            {"section": "进度成果", "pages": 5, "time_ratio": 0.35, "content": ["整体进度", "已完成里程碑", "核心成果数据", "重点工作详情"]},
            {"section": "问题与解决", "pages": 3, "time_ratio": 0.2, "content": ["遇到的问题", "解决方案", "风险与应对"]},
            {"section": "后续计划", "pages": 2, "time_ratio": 0.15, "content": ["下一步计划", "资源需求"]},
            {"section": "结尾致谢", "pages": 1, "time_ratio": 0.1, "content": ["总结与Q&A"]},
        ]
    },
    "方案提案": {
        "name": "方案提案/商业计划",
        "base_pages": 22,
        "structure": [
            {"section": "开场导入", "pages": 2, "time_ratio": 0.08, "content": ["封面页", "目录页"]},
            {"section": "背景痛点", "pages": 3, "time_ratio": 0.15, "content": ["行业背景", "现状痛点", "问题诊断"]},
            {"section": "解决方案", "pages": 7, "time_ratio": 0.3, "content": ["方案总览", "方案核心模块", "核心优势", "技术/实施路径", "竞品对比"]},
            {"section": "价值收益", "pages": 3, "time_ratio": 0.15, "content": ["预期效果", "ROI分析", "成功案例"]},
            {"section": "实施计划", "pages": 4, "time_ratio": 0.17, "content": ["实施路线图", "团队配置", "预算规划", "风险评估"]},
            {"section": "结尾推进", "pages": 3, "time_ratio": 0.15, "content": ["为什么选我们", "下一步行动", "Q&A"]},
        ]
    },
    "培训分享": {
        "name": "培训分享/知识传递",
        "base_pages": 28,
        "structure": [
            {"section": "开场导入", "pages": 3, "time_ratio": 0.1, "content": ["封面页", "自我介绍", "目录/议程"]},
            {"section": "为什么学", "pages": 2, "time_ratio": 0.08, "content": ["背景与价值", "学习目标"]},
            {"section": "基础概念", "pages": 5, "time_ratio": 0.2, "content": ["核心概念一", "核心概念二", "方法论框架"]},
            {"section": "实操方法", "pages": 8, "time_ratio": 0.3, "content": ["步骤一", "步骤二", "步骤三", "案例演示", "常见误区"]},
            {"section": "工具资源", "pages": 3, "time_ratio": 0.1, "content": ["工具推荐", "学习资源", "进阶路径"]},
            {"section": "互动练习", "pages": 3, "time_ratio": 0.1, "content": ["课堂练习", "Q&A互动", "答疑"]},
            {"section": "总结结尾", "pages": 4, "time_ratio": 0.12, "content": ["要点回顾", "行动建议", "金句收尾", "感谢页"]},
        ]
    },
    "竞聘述职": {
        "name": "竞聘述职报告",
        "base_pages": 18,
        "structure": [
            {"section": "开场导入", "pages": 2, "time_ratio": 0.1, "content": ["封面页", "自我介绍"]},
            {"section": "工作回顾", "pages": 5, "time_ratio": 0.25, "content": ["岗位认知", "主要工作成果", "关键业绩数据", "能力成长"]},
            {"section": "优势分析", "pages": 3, "time_ratio": 0.15, "content": ["核心优势", "胜任力分析", "过往亮点"]},
            {"section": "工作规划", "pages": 5, "time_ratio": 0.3, "content": ["岗位理解", "工作目标", "实施路径", "团队建设"]},
            {"section": "表态结尾", "pages": 3, "time_ratio": 0.2, "content": ["信心与承诺", "感恩致谢", "Q&A"]},
        ]
    },
    "数据报告": {
        "name": "数据分析报告",
        "base_pages": 16,
        "structure": [
            {"section": "开场导入", "pages": 2, "time_ratio": 0.1, "content": ["封面页", "报告说明"]},
            {"section": "数据概览", "pages": 2, "time_ratio": 0.1, "content": ["核心指标总览", "数据看板"]},
            {"section": "详细分析", "pages": 7, "time_ratio": 0.4, "content": ["趋势分析", "结构分析", "对比分析", "细分维度分析", "异常分析"]},
            {"section": "洞察发现", "pages": 3, "time_ratio": 0.2, "content": ["关键发现", "原因分析", "业务洞察"]},
            {"section": "建议行动", "pages": 2, "time_ratio": 0.15, "content": ["改进建议", "下一步行动"]},
            {"section": "结尾", "pages": 0, "time_ratio": 0.05, "content": ["Q&A"]},
        ]
    },
}


# 呈现方式推荐
CHART_RECOMMENDATIONS = {
    "数据对比": {"chart": "柱状图/条形图", "scenario": "展示不同类别数据的大小对比"},
    "趋势变化": {"chart": "折线图/面积图", "scenario": "展示数据随时间的变化趋势"},
    "占比构成": {"chart": "饼图/环形图", "scenario": "展示各部分占整体的比例"},
    "流程步骤": {"chart": "流程图/时间轴", "scenario": "展示按顺序的步骤或事件"},
    "分类列举": {"chart": "图标+文字列表", "scenario": "展示分类并列的信息点"},
    "逻辑关系": {"chart": "思维导图/矩阵图", "scenario": "展示概念间的关联关系"},
    "问题分析": {"chart": "鱼骨图/金字塔", "scenario": "深度归因或层次分析"},
    "对比分析": {"chart": "对比表格/双栏", "scenario": "对比两个方案的优劣势"},
    "目标计划": {"chart": "甘特图/路线图", "scenario": "展示时间维度的规划安排"},
    "转化漏斗": {"chart": "漏斗图", "scenario": "展示各环节转化率"},
}


# 配色方案
COLOR_SCHEMES = {
    "商务蓝": {"primary": "#1E88E5", "secondary": "#FF9800", "background": "#FFFFFF", "text": "#333333"},
    "科技感": {"primary": "#2196F3", "secondary": "#00E5FF", "background": "#0A1929", "text": "#FFFFFF"},
    "温暖橙": {"primary": "#FF6B35", "secondary": "#FFD166", "background": "#FFFFFF", "text": "#333333"},
    "自然绿": {"primary": "#4CAF50", "secondary": "#8BC34A", "background": "#FFFFFF", "text": "#333333"},
    "高端紫": {"primary": "#7C4DFF", "secondary": "#E040FB", "background": "#FFFFFF", "text": "#333333"},
}


def generate_ppt_outline(topic: str, scene: str = "年终总结", 
                         duration_min: int = 20, audience: str = "领导") -> Dict:
    """
    生成PPT大纲
    
    Args:
        topic: 汇报主题
        scene: 汇报场景
        duration_min: 汇报时长（分钟）
        audience: 汇报对象
    
    Returns:
        PPT大纲结构
    """
    template = SCENE_TEMPLATES.get(scene, SCENE_TEMPLATES["年终总结"])
    
    # 根据时长调整页数
    if duration_min <= 5:
        page_multiplier = 0.6
    elif duration_min <= 10:
        page_multiplier = 0.8
    elif duration_min <= 20:
        page_multiplier = 1.0
    elif duration_min <= 30:
        page_multiplier = 1.2
    elif duration_min <= 60:
        page_multiplier = 1.5
    else:
        page_multiplier = 2.0
    
    total_pages = max(5, int(template["base_pages"] * page_multiplier))
    
    # 生成详细大纲
    outline = []
    page_num = 1
    
    for section in template["structure"]:
        section_pages = max(1, int(section["pages"] * page_multiplier))
        section_time = round(duration_min * section["time_ratio"], 1)
        
        section_detail = {
            "section": section["section"],
            "total_pages": section_pages,
            "estimated_time_min": section_time,
            "pages": []
        }
        
        for i, content_item in enumerate(section["content"]):
            if page_num > total_pages and i >= len(section["content"]) - 1:
                break
            
            page_detail = {
                "page_number": page_num,
                "title": _generate_page_title(topic, section["section"], content_item),
                "key_points": _generate_key_points(section["section"], content_item),
                "presentation_style": _recommend_presentation_style(section["section"], content_item),
                "speaking_time_min": round(section_time / section_pages, 1) if section_pages > 0 else 0
            }
            section_detail["pages"].append(page_detail)
            page_num += 1
        
        outline.append(section_detail)
    
    audience_tips = _get_audience_tips(audience)
    
    return {
        "topic": topic,
        "scene": template["name"],
        "audience": audience,
        "duration_min": duration_min,
        "total_pages": total_pages,
        "sections_count": len(outline),
        "outline": outline,
        "design_suggestion": _get_design_suggestion(scene),
        "color_scheme_recommendation": _recommend_color_scheme(scene),
        "audience_tips": audience_tips
    }


def _generate_page_title(topic: str, section: str, content_item: str) -> str:
    """生成页面标题"""
    title_map = {
        "封面页": f"{topic}",
        "目录页": "目录 / CONTENTS",
        "年度总览": "年度工作一页总览",
        "核心成果展示": "核心成果：关键数据突破",
        "存在的问题": "问题与挑战：正视不足",
        "原因分析": "原因深度剖析",
        "战略目标": "年度战略目标",
        "总结与Q&A": "感谢聆听 · 欢迎提问",
        "Q&A": "Q&A",
    }
    return title_map.get(content_item, content_item)


def _generate_key_points(section: str, content_item: str) -> List[str]:
    """生成页面要点提示"""
    key_points_map = {
        "封面页": ["主标题", "副标题/日期", "汇报人/部门"],
        "目录页": ["各章节标题", "章节序号"],
        "年度总览": ["核心KPI达成率", "关键里程碑", "年度关键词"],
        "核心成果展示": ["3-5个核心数据", "同比/环比对比", "亮点提炼"],
        "存在的问题": ["2-3个主要问题", "问题严重程度", "影响范围"],
        "原因分析": ["内部原因", "外部原因", "根本原因"],
        "战略目标": ["年度总目标", "核心KPI", "关键举措方向"],
    }
    return key_points_map.get(content_item, ["核心观点1", "核心观点2", "支撑数据"])


def _recommend_presentation_style(section: str, content_item: str) -> str:
    """推荐呈现方式"""
    style_map = {
        "封面页": "全屏背景图 + 大标题",
        "目录页": "数字序号 + 图标 + 文字",
        "年度总览": "时间轴 + 数据卡片",
        "核心成果展示": "大字数据 + 柱状图",
        "核心成果数据": "数据看板 + 多图表组合",
        "存在的问题": "问题列表 + 严重程度标注",
        "原因分析": "鱼骨图 / 5Why分析法",
        "战略目标": "全屏大字 + 关键词",
        "重点举措": "三栏/四栏并列 + 图标",
        "下一步计划": "甘特图 / 路线图",
        "总结与Q&A": "简洁致谢页",
    }
    return style_map.get(content_item, "文字要点 + 配图")


def _get_design_suggestion(scene: str) -> Dict:
    """设计风格建议"""
    designs = {
        "年终总结": {
            "style": "商务大气风",
            "colors": "深蓝主色 + 金色/橙色点缀",
            "font": "思源黑体 / 微软雅黑",
            "tip": "多用数据可视化，减少大段文字"
        },
        "项目汇报": {
            "style": "简洁专业风",
            "colors": "蓝色主色 + 绿色进度色",
            "font": "思源黑体",
            "tip": "进度和数据是重点，多用图表"
        },
        "方案提案": {
            "style": "高端大气风",
            "colors": "深色背景 + 亮色点缀",
            "font": "思源黑体加粗标题",
            "tip": "视觉冲击力要强，突出方案价值"
        },
        "培训分享": {
            "style": "清新活泼风",
            "colors": "多色系，明亮活泼",
            "font": "思源黑体",
            "tip": "图文并茂，适当增加趣味元素"
        },
        "竞聘述职": {
            "style": "专业稳重风",
            "colors": "深蓝/深灰主色 + 亮色点缀",
            "font": "思源黑体",
            "tip": "突出个人亮点，数据说话"
        },
        "数据报告": {
            "style": "数据驱动风",
            "colors": "深色背景 + 数据高亮色",
            "font": "等宽数字字体 + 思源黑体",
            "tip": "数据看板风格，图表为主文字为辅"
        },
    }
    return designs.get(scene, designs["年终总结"])


def _recommend_color_scheme(scene: str) -> str:
    """推荐配色方案"""
    scene_colors = {
        "年终总结": "商务蓝",
        "项目汇报": "商务蓝",
        "方案提案": "科技感",
        "培训分享": "温暖橙",
        "竞聘述职": "商务蓝",
        "数据报告": "科技感",
    }
    return scene_colors.get(scene, "商务蓝")


def _get_audience_tips(audience: str) -> List[str]:
    """不同受众的汇报技巧"""
    tips_map = {
        "领导": [
            "结论先行，先说结果再说过程",
            "关注数据和结果，少讲细节过程",
            "时间控制很重要，宁可提前不要超时",
            "准备好被打断提问，关键数据要记牢"
        ],
        "客户": [
            "站在客户角度讲价值，不要自说自话",
            "多讲客户收益，少讲技术细节",
            "案例和见证很重要",
            "结尾要有明确的行动号召"
        ],
        "同事": [
            "内容可以更细节，过程讲清楚",
            "多分享经验和方法论",
            "鼓励互动和讨论",
            "可以适当增加轻松的内容"
        ],
    }
    return tips_map.get(audience, ["内容清晰、逻辑严谨、重点突出"])


def calculate_time_allocation(total_minutes: int, sections: List[str]) -> Dict:
    """
    计算各部分时间分配
    
    Args:
        total_minutes: 总时长
        sections: 章节名称列表
    
    Returns:
        时间分配方案
    """
    allocation = {}
    remaining = total_minutes
    
    # 简化分配逻辑
    for i, section in enumerate(sections):
        if "开场" in section or "导入" in section:
            ratio = 0.1
        elif "结尾" in section or "致谢" in section:
            ratio = 0.1
        elif "问题" in section or "分析" in section:
            ratio = 0.15
        elif "规划" in section or "方案" in section:
            ratio = 0.3
        else:
            ratio = 0.35 / (len(sections) - 3) if len(sections) > 3 else 0.25
        
        minutes = round(total_minutes * ratio, 1)
        allocation[section] = {
            "minutes": minutes,
            "percentage": f"{int(ratio * 100)}%"
        }
    
    return allocation


def get_chart_recommendation(content_type: str) -> Dict:
    """获取图表推荐"""
    return CHART_RECOMMENDATIONS.get(content_type, {
        "chart": "文字列表 + 图标",
        "scenario": "通用信息展示"
    })


def get_color_scheme(name: str) -> Dict:
    """获取配色方案"""
    return COLOR_SCHEMES.get(name, COLOR_SCHEMES["商务蓝"])


# ===== 示例运行 =====
if __name__ == "__main__":
    # 测试：生成年终总结PPT大纲
    print("=" * 50)
    print("PPT大纲生成示例 - 年终总结")
    print("=" * 50)
    outline = generate_ppt_outline(
        topic="2026年度市场部工作总结",
        scene="年终总结",
        duration_min=20,
        audience="领导"
    )
    
    print(f"主题：{outline['topic']}")
    print(f"场景：{outline['scene']}")
    print(f"汇报对象：{outline['audience']}")
    print(f"预计页数：{outline['total_pages']}页")
    print(f"汇报时长：{outline['duration_min']}分钟")
    print(f"推荐配色：{outline['color_scheme_recommendation']}")
    print()
    
    for section in outline["outline"]:
        print(f"【{section['section']}】{section['total_pages']}页 / {section['estimated_time_min']}分钟")
        for page in section["pages"][:2]:
            print(f"  P{page['page_number']}: {page['title']}")
            print(f"       呈现方式：{page['presentation_style']}")
            print(f"       时长：约{page['speaking_time_min']}分钟")
        if len(section["pages"]) > 2:
            print(f"  ... 还有{len(section['pages']) - 2}页")
        print()
    
    # 测试：设计风格建议
    print("设计风格建议：")
    print(json.dumps(outline["design_suggestion"], ensure_ascii=False, indent=2))
    
    # 测试：受众建议
    print()
    print("受众适配建议：")
    for tip in outline["audience_tips"]:
        print(f"  - {tip}")
    
    # 测试：图表推荐
    print()
    print("=" * 50)
    print("图表类型推荐")
    print("=" * 50)
    for content_type in ["数据对比", "趋势变化", "转化漏斗", "流程步骤", "对比分析"]:
        rec = get_chart_recommendation(content_type)
        print(f"{content_type}: {rec['chart']} — {rec['scenario']}")
    
    # 测试：配色方案
    print()
    print("=" * 50)
    print("配色方案示例")
    print("=" * 50)
    for name, colors in list(COLOR_SCHEMES.items())[:3]:
        print(f"{name}: 主色{colors['primary']} 辅色{colors['secondary']}")
