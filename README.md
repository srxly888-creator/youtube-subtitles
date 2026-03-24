# 📺 YouTube 频道字幕库

> **创建时间**: 2026-03-24
> **频道数量**: 4 个
> **视频数量**: 20 个
> **字幕格式**: SRT

---

## 📋 频道列表

| 频道 | 定位 | 视频数 | 状态 |
|------|------|--------|------|
| **大鱼聊电动** | Tesla/电动车 | 5 | ✅ |
| **The Diary Of A CEO** | 商业访谈 | 5 | ✅ |
| **Artem Kirsanov** | 科技新闻 | 5 | ✅ |
| **New SciTech 新科技** | 中文科技 | 5 | ✅ |

---

## 📊 内容统计

### 主题分布

- **AI Agent**: 40%
- **Tesla/电动车**: 35%
- **科技新闻**: 15%
- **其他**: 10%

### 语言分布

- **中文**: 50%
- **英文**: 50%

---

## 🚀 快速开始

### 下载字幕

```bash
# 安装 yt-dlp
pip install yt-dlp

# 下载单个视频字幕
yt-dlp --write-auto-sub --sub-lang zh-Hans,zh-CN,zh,en \
  --skip-download --sub-format vtt --convert-subs srt \
  --output "%(title)s.%(ext)s" \
  "https://www.youtube.com/watch?v=VIDEO_ID"

# 批量下载（使用脚本）
./scripts/download-subtitles.sh
```

### 分析字幕

```python
# 使用 Python 分析
import pysrt

subs = pysrt.open('video.srt')
for sub in subs:
    print(f"{sub.start} --> {sub.end}: {sub.text}")
```

---

## 📚 使用场景

1. **内容学习** - 提取关键信息
2. **主题研究** - 追踪热点话题
3. **内容创作** - 选题灵感来源
4. **语言学习** - 双语字幕对照

---

## 🔧 工具

- **下载脚本**: `scripts/download-subtitles.sh`
- **分析脚本**: `scripts/analyze-subtitles.py`
- **索引生成**: `scripts/generate-index.sh`

---

## 📈 更新计划

- **每日更新**: 监控频道更新
- **每周分析**: 提取关键信息
- **每月汇总**: 生成学习报告

---

## 🤝 贡献

欢迎贡献：
- 新频道推荐
- 字幕翻译
- 分析工具

---

## 📄 许可证

MIT

---

**相关仓库**:
- [Knowledge Vault](https://github.com/srxly888-creator/knowledge-vault)
- [Agent Forge](https://github.com/srxly888-creator/openclaw-agent-forge)
