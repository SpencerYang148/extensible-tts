"""
TTS 引擎基类
定义所有 TTS 引擎必须实现的接口
"""

from abc import ABC, abstractmethod
from typing import Callable, Optional


class TTSEngine(ABC):
    """TTS 引擎抽象基类"""
    
    def __init__(self, voice: Optional[str] = None):
        """
        初始化 TTS 引擎
        
        Args:
            voice: 语音名称（可选）
        """
        self.voice = voice
    
    @abstractmethod
    async def synthesize(
        self,
        text: str,
        output_file: str,
        progress_callback: Optional[Callable[[int, int, str], None]] = None
    ) -> None:
        """
        将文本转换为语音
        
        Args:
            text: 要转换的文本
            output_file: 输出音频文件路径
            progress_callback: 进度回调函数 (当前段, 总段数, 消息)
        
        Raises:
            Exception: 转换失败时抛出异常
        """
        pass
    
    @abstractmethod
    def get_supported_voices(self) -> list[str]:
        """
        获取支持的语音列表
        
        Returns:
            语音名称列表
        """
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """引擎名称"""
        pass
    
    @property
    @abstractmethod
    def requires_network(self) -> bool:
        """是否需要网络连接"""
        pass

