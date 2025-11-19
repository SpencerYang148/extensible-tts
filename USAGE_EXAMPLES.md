# 使用示例

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

如果需要音频合并功能（处理长文本时），还需要安装 ffmpeg：

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get install ffmpeg

# Windows - 下载并添加到 PATH
# https://ffmpeg.org/download.html
```

### 2. 基本使用

最简单的用法，使用默认设置：

```bash
python main.py test_input.txt
```

这将：

- 读取 `test_input.txt` 文件
- 使用默认的 Edge TTS 引擎
- 使用默认语音（zh-CN-XiaoxiaoNeural）
- 输出到 `output/` 目录，文件名自动生成

## 详细示例

### 指定输出文件

```bash
python main.py test_input.txt -o my_audio.mp3
```

### 指定输出目录

```bash
python main.py test_input.txt --output-dir ./my_output
```

### 选择不同的语音

```bash
# 使用甜美女声
python main.py test_input.txt --voice zh-CN-XiaoyiNeural

# 使用成熟男声
python main.py test_input.txt --voice zh-CN-YunjianNeural

# 使用播音男声
python main.py test_input.txt --voice zh-CN-YunyangNeural
```

### 查看可用语音列表

```bash
python main.py test_input.txt --list-voices
```

### 处理长文本

对于超过 3000 字符的长文本，程序会自动分段处理：

```bash
# 默认每段 3000 字符
python main.py long_text.txt

# 自定义每段长度
python main.py long_text.txt --max-length 2000
```

### 组合使用

```bash
python main.py my_book.txt \
  --voice zh-CN-XiaoyiNeural \
  --output-dir ./audiobooks \
  --max-length 2500
```

## 实际应用场景

### 1. 制作有声读物

```bash
# 准备你的文本文件
cat > my_story.txt << EOF
第一章 开始

这是一个关于...的故事。
EOF

# 生成音频
python main.py my_story.txt \
  --voice zh-CN-XiaoxiaoNeural \
  -o audiobook_chapter1.mp3
```

### 2. 批量处理多个文件

创建一个 bash 脚本 `batch_convert.sh`：

```bash
#!/bin/bash

for file in texts/*.txt; do
    echo "处理: $file"
    python main.py "$file" --output-dir audiobooks/
done
```

运行：

```bash
chmod +x batch_convert.sh
./batch_convert.sh
```

### 3. 不同语音对比

```bash
# 生成多个版本进行对比
python main.py test.txt --voice zh-CN-XiaoxiaoNeural -o test_xiaoxiao.mp3
python main.py test.txt --voice zh-CN-XiaoyiNeural -o test_xiaoyi.mp3
python main.py test.txt --voice zh-CN-YunxiNeural -o test_yunxi.mp3
```

## 常见问题

### Q: 提示网络错误？

A: Edge TTS 需要网络连接。请检查：

- 网络连接是否正常
- 防火墙设置
- 代理配置

### Q: 音频质量如何调整？

A: Edge TTS 使用固定的高质量编码。如需调整，可以使用 ffmpeg 后处理：

```bash
ffmpeg -i input.mp3 -b:a 192k output.mp3
```

### Q: 支持其他语言吗？

A: 当前配置了中文语音。Edge TTS 支持多种语言，可以在 `tts_engine/edge_tts_engine.py` 中添加其他语音。

查看所有可用语音：

```bash
python -c "import asyncio; import edge_tts; asyncio.run(edge_tts.list_voices())"
```

### Q: 如何处理特殊符号或英文？

A: Edge TTS 会自动处理混合文本。对于特殊符号，建议：

- 数字：使用中文数字或让 TTS 自动读取
- 英文：TTS 会尝试用中文发音读英文
- 标点：会自动转换为语音停顿

## 性能优化

### 对于超长文本

```bash
# 增大分段长度，减少合并次数
python main.py very_long_text.txt --max-length 5000
```

### 并行处理（未来功能）

当前版本按顺序处理每个段落。未来版本可能支持并行处理以提高速度。

## 故障排除

### 依赖安装问题

```bash
# 升级 pip
pip install --upgrade pip

# 重新安装依赖
pip install -r requirements.txt --force-reinstall
```

### ffmpeg 未找到

如果看到 ffmpeg 相关错误：

```bash
# 检查 ffmpeg 是否安装
ffmpeg -version

# 如果未安装，按照上面的安装说明安装
```

### 权限错误

```bash
# 确保输出目录有写权限
chmod 755 output/

# 或使用其他目录
python main.py test.txt --output-dir ~/my_audio
```

## 高级用法

### 自定义文本预处理

编辑你的文本文件，添加适当的标点和段落：

```
这是第一段。

这是第二段，包含一些，逗号。

这是第三段！
```

良好的文本格式会带来更好的语音效果。

### 与其他工具集成

```bash
# 从 PDF 提取文本并转换
pdftotext document.pdf - | python main.py /dev/stdin -o document.mp3

# 从网页提取文本
curl -s https://example.com | html2text | python main.py /dev/stdin -o webpage.mp3
```

## 贡献和扩展

项目采用模块化设计，易于扩展：

- 添加新的 TTS 引擎：继承 `TTSEngine` 基类
- 自定义文本处理：修改 `utils/text_processor.py`
- 添加新功能：在 `main.py` 中添加命令行选项

欢迎提交 Pull Request！
