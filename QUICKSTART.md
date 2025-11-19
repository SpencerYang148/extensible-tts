# 快速开始指南

## 5 分钟上手 TTS 工具

### 第一步：安装依赖

**方式一：使用自动安装脚本（推荐）**

```bash
./setup.sh
```

**方式二：手动安装**

```bash
pip install -r requirements.txt
```

### 第二步：运行第一个示例

```bash
python3 main.py test_input.txt
```

就这么简单！音频文件会自动生成在 `output/` 目录。

### 第三步：查看结果

```bash
# 查看生成的文件
ls -lh output/

# 播放音频（macOS）
open output/*.mp3

# 播放音频（Linux）
xdg-open output/*.mp3
```

## 常用命令速查

### 查看帮助

```bash
python3 main.py --help
```

### 列出可用语音

```bash
python3 main.py test_input.txt --list-voices
```

### 使用不同语音

```bash
# 甜美女声
python3 main.py test_input.txt --voice zh-CN-XiaoyiNeural

# 成熟男声
python3 main.py test_input.txt --voice zh-CN-YunjianNeural
```

### 指定输出文件

```bash
python3 main.py test_input.txt -o my_audio.mp3
```

### 处理自己的文本

```bash
# 创建你的文本文件
echo "你好，这是一个测试。" > my_text.txt

# 转换为语音
python3 main.py my_text.txt
```

## 下一步

- 📖 阅读 [README.md](README.md) 了解完整功能
- 💡 查看 [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md) 学习更多用法
- 🔧 阅读 [PROJECT_INFO.md](PROJECT_INFO.md) 了解技术细节

## 遇到问题？

### 提示 "No module named 'click'"

```bash
pip install -r requirements.txt
```

### 提示 "ffmpeg not found"（仅长文本需要）

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get install ffmpeg
```

### 网络连接错误

Edge TTS 需要网络连接。请检查：
- 网络是否正常
- 防火墙设置
- 代理配置

## 技巧

### 💡 提示 1：文本格式

良好的文本格式会带来更好的语音效果：

```
这是第一段。

这是第二段，包含适当的标点。

这是第三段！
```

### 💡 提示 2：选择合适的语音

不同场景选择不同语音：
- **有声读物**: `zh-CN-XiaoxiaoNeural`（温柔女声）
- **新闻播报**: `zh-CN-YunyangNeural`（播音男声）
- **对话内容**: `zh-CN-YunxiNeural`（年轻男声）

### 💡 提示 3：批量处理

```bash
for file in *.txt; do
    python3 main.py "$file"
done
```

## 开始创作吧！ 🎉

现在你已经掌握了基本用法，可以开始：
- 📚 制作有声读物
- 🎙️ 创建播客内容
- 📖 转换学习资料
- ♿ 提供无障碍访问

祝你使用愉快！

