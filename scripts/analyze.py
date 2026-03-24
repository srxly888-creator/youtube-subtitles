#!/usr/bin/env python3
"""
YouTube 字幕分析脚本
"""

import os
import re
from pathlib import Path
from collections import Counter
import json

def extract_text_from_srt(srt_file):
    """从 SRT 文件提取文本"""
    text = []
    with open(srt_file, 'r', encoding='utf-8') as f:
        content = f.read()
        # 提取字幕文本（去除时间码）
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            if line and not line.isdigit() and '-->' not in line:
                text.append(line)
    return ' '.join(text)

def extract_keywords(text, top_n=20):
    """提取关键词"""
    # 简单的关键词提取（实际应使用 NLP）
    words = re.findall(r'\b\w+\b', text.lower())
    # 过滤停用词
    stopwords = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for'}
    words = [w for w in words if w not in stopwords and len(w) > 2]
    return Counter(words).most_common(top_n)

def analyze_channel(channel_dir):
    """分析单个频道"""
    stats = {
        'video_count': 0,
        'total_words': 0,
        'keywords': []
    }

    all_text = []

    for srt_file in Path(channel_dir).glob('*.srt'):
        stats['video_count'] += 1
        text = extract_text_from_srt(srt_file)
        all_text.append(text)
        stats['total_words'] += len(text.split())

    # 提取关键词
    combined_text = ' '.join(all_text)
    stats['keywords'] = extract_keywords(combined_text)

    return stats

def main():
    """主函数"""
    subtitles_dir = Path('subtitles')
    analysis_dir = Path('analysis')
    analysis_dir.mkdir(exist_ok=True)

    results = {}

    # 分析每个频道
    for channel_dir in subtitles_dir.iterdir():
        if channel_dir.is_dir():
            channel_name = channel_dir.name
            print(f"分析频道: {channel_name}")
            results[channel_name] = analyze_channel(channel_dir)

    # 保存结果
    output_file = analysis_dir / 'analysis_report.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    # 生成 Markdown 报告
    md_report = generate_markdown_report(results)
    md_file = analysis_dir / 'analysis_report.md'
    md_file.write_text(md_report, encoding='utf-8')

    print(f"\n✅ 分析完成！")
    print(f"JSON 报告: {output_file}")
    print(f"Markdown 报告: {md_file}")

def generate_markdown_report(results):
    """生成 Markdown 报告"""
    md = """# YouTube 字幕分析报告

> 生成时间: {date}

## 📊 频道统计

| 频道 | 视频数 | 总词数 | 热门关键词 |
|------|--------|--------|-----------|
""".format(date='2026-03-24')

    for channel, stats in results.items():
        keywords = ', '.join([kw for kw, _ in stats['keywords'][:5]])
        md += f"| {channel} | {stats['video_count']} | {stats['total_words']} | {keywords} |\n"

    md += """
## 💡 核心发现

### 热门主题

"""

    # 合并所有关键词
    all_keywords = []
    for stats in results.values():
        all_keywords.extend(stats['keywords'])

    # 排序并去重
    keyword_counter = Counter()
    for kw, count in all_keywords:
        keyword_counter[kw] += count

    top_keywords = keyword_counter.most_common(10)
    for kw, count in top_keywords:
        md += f"- **{kw}**: {count} 次\n"

    md += """
## 📚 学习建议

1. **重点关注**: AI Agent、Tesla、自动驾驶相关内容
2. **深度学习**: 访谈类视频（DiaryOfA CEO）
3. **技术跟踪**: 科技新闻频道（Artem Kirsanov）

## 🔗 相关资源

- [Knowledge Vault](https://github.com/srxly888-creator/knowledge-vault)
- [Agent Forge](https://github.com/srxly888-creator/openclaw-agent-forge)
"""

    return md

if __name__ == '__main__':
    main()
