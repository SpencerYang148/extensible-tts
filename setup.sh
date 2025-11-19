#!/bin/bash

# TTS 项目安装脚本

echo "=================================="
echo "TTS 文本转语音工具 - 安装脚本"
echo "=================================="
echo ""

# 检查 Python 版本
echo "检查 Python 版本..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 python3"
    echo "请先安装 Python 3.7 或更高版本"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✅ 找到 Python $PYTHON_VERSION"
echo ""

# 检查 pip
echo "检查 pip..."
if ! command -v pip3 &> /dev/null; then
    echo "❌ 错误: 未找到 pip3"
    echo "请先安装 pip"
    exit 1
fi
echo "✅ pip 可用"
echo ""

# 安装 Python 依赖
echo "安装 Python 依赖..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ 依赖安装失败"
    exit 1
fi
echo "✅ Python 依赖安装完成"
echo ""

# 检查 ffmpeg
echo "检查 ffmpeg（音频合并功能需要）..."
if command -v ffmpeg &> /dev/null; then
    FFMPEG_VERSION=$(ffmpeg -version 2>&1 | head -n1)
    echo "✅ 找到 $FFMPEG_VERSION"
else
    echo "⚠️  未找到 ffmpeg"
    echo ""
    echo "ffmpeg 用于合并长文本生成的多个音频片段。"
    echo "如果你只处理短文本（< 3000 字符），可以不安装。"
    echo ""
    echo "安装方法:"
    echo "  macOS:   brew install ffmpeg"
    echo "  Ubuntu:  sudo apt-get install ffmpeg"
    echo "  Windows: 从 https://ffmpeg.org/download.html 下载"
    echo ""
fi

# 创建输出目录
echo "创建输出目录..."
mkdir -p output
echo "✅ 输出目录已创建"
echo ""

# 测试安装
echo "测试安装..."
python3 main.py --help > /dev/null 2>&1

if [ $? -eq 0 ]; then
    echo "✅ 安装成功！"
    echo ""
    echo "=================================="
    echo "快速开始"
    echo "=================================="
    echo ""
    echo "1. 查看帮助:"
    echo "   python3 main.py --help"
    echo ""
    echo "2. 运行示例:"
    echo "   python3 main.py test_input.txt"
    echo ""
    echo "3. 列出可用语音:"
    echo "   python3 main.py test_input.txt --list-voices"
    echo ""
    echo "4. 查看更多示例:"
    echo "   cat USAGE_EXAMPLES.md"
    echo ""
else
    echo "⚠️  安装可能存在问题，但基本文件已就绪"
    echo "请尝试手动运行: python3 main.py --help"
fi

