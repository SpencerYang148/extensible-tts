# TTS 文本转语音工具

一个灵活的命令行文本转语音工具，支持多种 TTS 引擎。

## 安装

```bash
pip install -r requirements.txt
```

如果需要音频合并功能，还需要安装 ffmpeg：
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get install ffmpeg

# Windows
# 下载 ffmpeg 并添加到 PATH
```

## 使用方法

### 基本使用

```bash
python main.py input.txt
```

### 指定输出路径

```bash
python main.py input.txt -o /path/to/output.mp3
```

### 指定输出目录

```bash
python main.py input.txt --output-dir ./my_output
```

### 选择语音

```bash
python main.py input.txt --voice zh-CN-XiaoyiNeural
```

### 切换 TTS 引擎

```bash
# 使用 Edge TTS (默认)
python main.py input.txt --engine edge

# 未来可以添加其他引擎
# python main.py input.txt --engine coqui
```

## 可用的中文语音

- `zh-CN-XiaoxiaoNeural` - 女声（温柔）
- `zh-CN-XiaoyiNeural` - 女声（甜美）
- `zh-CN-XiaohanNeural` - 女声（成熟）
- `zh-CN-YunxiNeural` - 男声（年轻）
- `zh-CN-YunjianNeural` - 男声（成熟）
- `zh-CN-YunyangNeural` - 男声（播音）

## 项目结构

```
tts/
├── main.py              # 命令行入口
├── tts_engine/          # TTS 引擎抽象层
│   ├── __init__.py
│   ├── base.py          # 基础接口
│   └── edge_tts.py      # Edge TTS 实现
├── utils/               # 工具函数
│   ├── __init__.py
│   └── text_processor.py
├── output/              # 默认输出目录
├── requirements.txt     # 依赖
└── README.md
```

## 特性

- ✅ 支持长文本自动分段处理
- ✅ 实时进度显示
- ✅ 自动合并音频片段
- ✅ 可扩展的引擎架构
- ✅ 详细的错误提示
- ✅ 多种语音选择

