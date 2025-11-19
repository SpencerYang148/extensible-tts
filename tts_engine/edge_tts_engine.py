"""
Edge TTS 引擎实现
使用 Microsoft Edge 的在线 TTS 服务
"""

import edge_tts
from typing import Callable, Optional
from .base import TTSEngine


class EdgeTTSEngine(TTSEngine):
    """Edge TTS 引擎实现"""
    
    # 常用中文语音
    CHINESE_VOICES = [
        'zh-CN-XiaoxiaoNeural',  # 女声（温柔）
        'zh-CN-XiaoyiNeural',    # 女声（甜美）
        'zh-CN-XiaohanNeural',   # 女声（成熟）
        'zh-CN-YunxiNeural',     # 男声（年轻）
        'zh-CN-YunjianNeural',   # 男声（成熟）
        'zh-CN-YunyangNeural',   # 男声（播音）
    ]
    
    DEFAULT_VOICE = 'zh-CN-XiaoxiaoNeural'
    
    def __init__(self, voice: Optional[str] = None):
        """
        初始化 Edge TTS 引擎
        
        Args:
            voice: 语音名称，默认使用 zh-CN-XiaoxiaoNeural
        """
        super().__init__(voice or self.DEFAULT_VOICE)
    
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
        try:
            if progress_callback:
                progress_callback(0, 1, f"开始使用 {self.voice} 合成语音...")
            
            # 创建 TTS 通信对象
            communicate = edge_tts.Communicate(text, self.voice)
            
            # 保存音频文件
            await communicate.save(output_file)
            
            if progress_callback:
                progress_callback(1, 1, "语音合成完成")
                
        except Exception as e:
            raise Exception(f"Edge TTS 合成失败: {str(e)}")
    
    def get_supported_voices(self) -> list[str]:
        """
        获取支持的语音列表
        
        Returns:
            语音名称列表
        """
        return self.CHINESE_VOICES.copy()
    
    @property
    def name(self) -> str:
        """引擎名称"""
        return "Edge TTS"
    
    @property
    def requires_network(self) -> bool:
        """是否需要网络连接"""
        return True

