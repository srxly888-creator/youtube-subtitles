# YouTube 字幕下载与分析工具

自动下载 YouTube 频道字幕并生成分析报告。

## 快速开始

```bash
# 1. 安装依赖
pip install yt-dlp pysrt

# 2. 配置频道列表
echo "https://www.youtube.com/@channel_name" >> channels.txt

# 3. 运行下载脚本
./scripts/download-subtitles.sh

# 4. 查看分析报告
cat analysis/analysis_report.md
```

## 功能

- ✅ 自动下载字幕（支持中英文）
- ✅ 批量处理多个频道
- ✅ 关键词提取与分析
- ✅ 生成可视化报告

## 许可证

MIT
