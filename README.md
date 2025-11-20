# TTS 文本转语音工具

一个灵活的命令行文本转语音工具，支持多种 TTS 引擎。

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 目录

- [一、项目介绍](#一项目介绍)
- [二、使用方法](#二使用方法)
- [三、设计架构](#三设计架构)

---

## 一、项目介绍

### 1.1 项目概述

这是一个基于 Python 的命令行 TTS 工具，可以将文本文件转换为自然流畅的语音。主要特点：

- 🎯 **易用性**：简洁的命令行界面，开箱即用
- 🚀 **功能完整**：支持长文本自动分段、多种语音、实时进度显示
- 🏗️ **架构优秀**：模块化设计，易于扩展新的 TTS 引擎
- 📖 **文档齐全**：完善的使用文档和代码注释

### 1.2 核心特性

- ✅ **长文本处理**：自动分段处理，支持任意长度文本
- ✅ **多种语音**：6 种中文语音（3 女声 + 3 男声）
- ✅ **实时进度**：清晰的进度提示和错误信息
- ✅ **音频合并**：自动合并多个片段为完整音频（需 ffmpeg）
- ✅ **容错处理**：合并失败时保留片段文件，不丢失数据
- ✅ **可扩展**：插件式架构，易于添加新引擎

### 1.3 技术栈

- **Python 3.7+**：主要编程语言
- **Edge TTS**：微软 Edge 的在线 TTS 服务
- **Click**：命令行界面框架
- **Pydub**：音频处理库
- **FFmpeg**：音频合并工具（可选，长文本推荐）

### 1.4 应用场景

- 📚 制作有声读物
- 🎙️ 创建播客内容
- 📖 转换学习资料
- ♿ 提供无障碍访问
- 🎬 视频配音旁白

---

## 二、使用方法

### 2.1 快速开始

#### 安装依赖

**方式一：自动安装（推荐）**

```bash
./setup.sh
```

**方式二：手动安装**

```bash
pip install -r requirements.txt
```

**可选：安装 ffmpeg（长文本推荐）**

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get install ffmpeg

# Windows
# 下载 ffmpeg 并添加到 PATH: https://ffmpeg.org/download.html
```

#### 运行第一个示例

```bash
python3 main.py test_input.txt
```

音频文件会自动生成在 `output/` 目录。

### 2.2 基本用法

#### 查看帮助

```bash
python3 main.py --help
```

#### 基本转换

```bash
# 使用默认设置
python3 main.py input.txt

# 指定输出文件
python3 main.py input.txt -o output.mp3

# 指定输出目录
python3 main.py input.txt --output-dir ./my_audio
```

#### 选择语音

```bash
# 列出可用语音
python3 main.py test_input.txt --list-voices

# 使用甜美女声
python3 main.py input.txt --voice zh-CN-XiaoyiNeural

# 使用成熟男声
python3 main.py input.txt --voice zh-CN-YunjianNeural

# 使用播音男声
python3 main.py input.txt --voice zh-CN-YunyangNeural
```

#### 处理长文本

```bash
# 默认每段 3000 字符
python3 main.py long_text.txt

# 自定义分段长度
python3 main.py long_text.txt --max-length 2000
```

#### 组合使用

```bash
python3 main.py my_book.txt \
  --voice zh-CN-XiaoyiNeural \
  --output-dir ./audiobooks \
  --max-length 2500
```

### 2.3 可用语音

| 语音名称               | 性别 | 特点 | 适用场景           |
| ---------------------- | ---- | ---- | ------------------ |
| `zh-CN-XiaoxiaoNeural` | 女   | 温柔 | 有声读物、睡前故事 |
| `zh-CN-XiaoyiNeural`   | 女   | 甜美 | 轻松内容、对话     |
| `zh-CN-XiaohanNeural`  | 女   | 成熟 | 正式内容、新闻     |
| `zh-CN-YunxiNeural`    | 男   | 年轻 | 年轻化内容、教程   |
| `zh-CN-YunjianNeural`  | 男   | 成熟 | 严肃内容、文档     |
| `zh-CN-YunyangNeural`  | 男   | 播音 | 新闻播报、专业内容 |

### 2.4 实际应用示例

#### 制作有声读物

```bash
# 准备文本文件
cat > my_story.txt << EOF
第一章 开始

这是一个关于...的故事。
EOF

# 生成音频
python3 main.py my_story.txt \
  --voice zh-CN-XiaoxiaoNeural \
  -o audiobook_chapter1.mp3
```

#### 批量处理多个文件

创建脚本 `batch_convert.sh`：

```bash
#!/bin/bash
for file in texts/*.txt; do
    echo "处理: $file"
    python3 main.py "$file" --output-dir audiobooks/
done
```

运行：

```bash
chmod +x batch_convert.sh
./batch_convert.sh
```

## 三、设计架构

### 3.1 项目结构

```
tts/
├── main.py                    # 命令行入口，处理用户输入和流程控制
├── requirements.txt           # Python 依赖包列表
├── setup.sh                   # 自动安装脚本（Linux/macOS）
├── test_input.txt            # 测试用例文本
├── README.md                 # 项目文档（本文件）
├── LICENSE                   # MIT 开源协议
├── .gitignore               # Git 忽略规则
│
├── tts_engine/              # TTS 引擎抽象层
│   ├── __init__.py         # 包初始化，提供工厂函数
│   ├── base.py             # TTSEngine 抽象基类
│   └── edge_tts_engine.py  # Edge TTS 实现
│
├── utils/                   # 工具函数
│   ├── __init__.py         # 包初始化
│   └── text_processor.py   # 文本分割和音频合并
│
└── output/                  # 默认输出目录（自动创建）
```

### 3.7 扩展开发

#### 添加新的 TTS 引擎

1. 在 `tts_engine/` 目录创建新文件，如 `my_engine.py`
2. 继承 `TTSEngine` 基类
3. 实现所有抽象方法
4. 在 `__init__.py` 中注册引擎
5. 更新文档和测试

示例：

```python
from .base import TTSEngine

class MyEngine(TTSEngine):
    async def synthesize(self, text, output_file, progress_callback=None):
        # 实现合成逻辑
        pass

    def get_supported_voices(self):
        return ['voice1', 'voice2']

    @property
    def name(self):
        return "My Engine"

    @property
    def requires_network(self):
        return False
```

### 3.8 未来扩展方向

#### 更多 TTS 引擎

- **Coqui TTS**：开源本地引擎
- **PaddleSpeech**：百度开源引擎
- **Azure TTS**：微软云服务
- **Google TTS**：谷歌云服务

#### 功能增强

- 并行处理：多段同时合成
- 语音调节：语速、音调、音量
- 情感控制：不同情感的语音
- SSML 支持：更精细的语音控制

#### 用户界面

- Web 界面：基于 Flask/FastAPI
- GUI 应用：基于 PyQt/Tkinter
- 移动应用：通过 API 服务

#### 高级特性

- 多语言混读：自动识别和切换
- 角色配音：不同角色不同语音
- 背景音乐：添加背景音效
- 字幕生成：同步生成字幕文件

---

## 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 致谢

- Microsoft Edge TTS 团队
- 所有开源依赖的作者
- 社区贡献者

## 联系方式

- 问题反馈：通过 GitHub Issues
- 功能建议：通过 GitHub Discussions

---

**版本**：1.0.0  
**最后更新**：2025-11-20  
**维护状态**：活跃开发中
