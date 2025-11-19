# TTS 项目信息

## 项目概述

这是一个功能完整的命令行文本转语音（TTS）工具，采用模块化设计，易于扩展和维护。

## 技术栈

- **Python 3.7+**: 主要编程语言
- **Edge TTS**: 微软 Edge 浏览器的在线 TTS 服务
- **Click**: 命令行界面框架
- **Pydub**: 音频处理库
- **FFmpeg**: 音频合并工具（可选）

## 项目结构

```
tts/
├── main.py                    # 命令行入口，处理用户输入和流程控制
├── requirements.txt           # Python 依赖包列表
├── setup.sh                   # 自动安装脚本（Linux/macOS）
├── test_input.txt            # 测试用例文本
├── README.md                 # 项目说明文档
├── USAGE_EXAMPLES.md         # 详细使用示例
├── PROJECT_INFO.md           # 项目信息（本文件）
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

## 核心模块说明

### 1. main.py

**职责**: 命令行接口和主流程控制

**主要功能**:
- 解析命令行参数
- 读取和验证输入文件
- 调用 TTS 引擎进行转换
- 显示进度信息
- 错误处理和用户提示

**关键函数**:
- `main()`: Click 命令行入口
- `process_tts()`: 异步 TTS 处理流程
- `generate_output_filename()`: 生成输出文件名

### 2. tts_engine/base.py

**职责**: 定义 TTS 引擎接口规范

**设计模式**: 抽象工厂模式

**核心接口**:
```python
class TTSEngine(ABC):
    async def synthesize(text, output_file, progress_callback)
    def get_supported_voices() -> list[str]
    @property name -> str
    @property requires_network -> bool
```

**扩展性**: 新增引擎只需继承此基类并实现抽象方法

### 3. tts_engine/edge_tts_engine.py

**职责**: Edge TTS 的具体实现

**特性**:
- 支持 6 种中文语音（3 女声 + 3 男声）
- 异步音频生成
- 自动错误处理
- 进度回调支持

**默认语音**: zh-CN-XiaoxiaoNeural（温柔女声）

### 4. utils/text_processor.py

**职责**: 文本处理和音频操作

**主要功能**:

#### `split_text(text, max_length=3000)`
- 智能文本分段
- 按段落和句子分割
- 保持语义完整性
- 避免在句子中间截断

#### `merge_audio_files(audio_files, output_file, delete_source=True)`
- 合并多个音频片段
- 支持多种音频格式
- 自动清理临时文件

#### `validate_text_file(file_path)`
- 文件存在性检查
- 编码自动检测（UTF-8/GBK）
- 内容验证

### 5. tts_engine/__init__.py

**职责**: 引擎工厂和包导出

**工厂函数**:
```python
def get_engine(engine_name: str, **kwargs) -> TTSEngine
```

**支持的引擎**:
- `edge`: Edge TTS（已实现）
- 预留扩展: `coqui`, `paddlespeech` 等

## 设计特点

### 1. 模块化架构

- **分离关注点**: UI、业务逻辑、工具函数各自独立
- **易于测试**: 每个模块可独立测试
- **便于维护**: 修改一个模块不影响其他模块

### 2. 可扩展性

- **插件式引擎**: 通过继承基类轻松添加新引擎
- **工厂模式**: 统一的引擎创建接口
- **配置化**: 语音、参数等可灵活配置

### 3. 用户友好

- **清晰的进度提示**: 实时显示处理状态
- **详细的错误信息**: 帮助用户快速定位问题
- **智能默认值**: 开箱即用，无需复杂配置
- **灵活的参数**: 支持多种使用场景

### 4. 健壮性

- **异常处理**: 完善的错误捕获和恢复
- **资源清理**: 自动清理临时文件
- **编码兼容**: 支持多种文本编码
- **网络容错**: 处理网络异常情况

## 工作流程

### 短文本处理流程

```
用户输入 → 读取文件 → 验证文本 → 调用 TTS 引擎 → 生成音频 → 保存文件
```

### 长文本处理流程

```
用户输入 → 读取文件 → 验证文本 → 文本分段
    ↓
逐段处理:
    段落1 → TTS → temp_1.mp3
    段落2 → TTS → temp_2.mp3
    段落N → TTS → temp_N.mp3
    ↓
合并音频 → 删除临时文件 → 保存最终文件
```

## 性能考虑

### 时间复杂度
- 文本分割: O(n)，n 为文本长度
- TTS 合成: 取决于网络和服务器
- 音频合并: O(m)，m 为音频文件数量

### 空间复杂度
- 内存占用: 主要是文本和临时音频数据
- 磁盘占用: 临时文件会自动清理

### 优化策略
- 流式处理: 逐段生成，避免一次性加载
- 异步操作: 使用 asyncio 提高效率
- 智能分段: 平衡段数和单段长度

## 依赖说明

### 核心依赖

1. **edge-tts (>=6.1.9)**
   - 用途: 与 Edge TTS 服务通信
   - 许可: GPL-3.0
   - 网络: 需要

2. **click (>=8.1.0)**
   - 用途: 命令行界面
   - 许可: BSD-3-Clause
   - 网络: 不需要

3. **pydub (>=0.25.1)**
   - 用途: 音频处理
   - 许可: MIT
   - 网络: 不需要

### 可选依赖

1. **ffmpeg**
   - 用途: 音频格式转换和合并
   - 安装: 系统级工具
   - 必需性: 长文本处理时必需

## 未来扩展方向

### 1. 更多 TTS 引擎

- **Coqui TTS**: 开源本地引擎
- **PaddleSpeech**: 百度开源引擎
- **Azure TTS**: 微软云服务
- **Google TTS**: 谷歌云服务

### 2. 功能增强

- 并行处理: 多段同时合成
- 语音调节: 语速、音调、音量
- 情感控制: 不同情感的语音
- SSML 支持: 更精细的语音控制

### 3. 用户界面

- Web 界面: 基于 Flask/FastAPI
- GUI 应用: 基于 PyQt/Tkinter
- 移动应用: 通过 API 服务

### 4. 高级特性

- 多语言混读: 自动识别和切换
- 角色配音: 不同角色不同语音
- 背景音乐: 添加背景音效
- 字幕生成: 同步生成字幕文件

## 开发指南

### 添加新的 TTS 引擎

1. 在 `tts_engine/` 目录创建新文件，如 `my_engine.py`
2. 继承 `TTSEngine` 基类
3. 实现所有抽象方法
4. 在 `__init__.py` 中注册引擎
5. 更新文档和测试

示例:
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

### 贡献代码

1. Fork 项目
2. 创建特性分支: `git checkout -b feature/amazing-feature`
3. 提交更改: `git commit -m 'Add amazing feature'`
4. 推送分支: `git push origin feature/amazing-feature`
5. 提交 Pull Request

### 代码规范

- 遵循 PEP 8 风格指南
- 使用类型注解
- 编写文档字符串
- 添加单元测试

## 许可证

MIT License - 详见 LICENSE 文件

## 联系方式

- 问题反馈: 通过 GitHub Issues
- 功能建议: 通过 GitHub Discussions
- 安全问题: 私密联系维护者

## 致谢

- Microsoft Edge TTS 团队
- 所有开源依赖的作者
- 社区贡献者

---

**版本**: 1.0.0  
**最后更新**: 2025-11-19  
**维护状态**: 活跃开发中

