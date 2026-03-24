#!/bin/bash
# YouTube 字幕下载与分析脚本

set -e

# 配置
CHANNELS_FILE="channels.txt"
OUTPUT_DIR="subtitles"
ANALYSIS_DIR="analysis"

# 创建目录
mkdir -p "$OUTPUT_DIR" "$ANALYSIS_DIR"

# 读取频道列表
mapfile -t CHANNELS < "$CHANNELS_FILE"

echo "📺 开始下载 YouTube 字幕..."
echo "频道数量: ${#CHANNELS[@]}"
echo ""

# 下载字幕
for channel_url in "${CHANNELS[@]}"; do
  echo "🎬 处理: $channel_url"

  # 提取频道名称
  channel_name=$(echo "$channel_url" | sed 's/.*@//')
  channel_dir="$OUTPUT_DIR/$channel_name"
  mkdir -p "$channel_dir"

  # 下载最近 5 个视频的字幕
  yt-dlp --write-auto-sub --sub-lang zh-Hans,zh-CN,zh,en \
    --skip-download --sub-format vtt --convert-subs srt \
    --output "$channel_dir/%(title)s.%(ext)s" \
    --playlist-end 5 \
    "$channel_url" 2>&1 | grep -E "(Downloading|has already" || true

  echo "   ✅ 完成: $channel_name"
done

echo ""
echo "📊 分析字幕..."

# 分析字幕
python3 scripts/analyze.py

echo ""
echo "🎉 完成！"
echo "字幕目录: $OUTPUT_DIR"
echo "分析报告: $ANALYSIS_DIR"
