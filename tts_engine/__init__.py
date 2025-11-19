"""
TTS Engine Package
提供统一的 TTS 引擎接口和多种实现
"""

from .base import TTSEngine
from .edge_tts_engine import EdgeTTSEngine

__all__ = ['TTSEngine', 'EdgeTTSEngine']


def get_engine(engine_name: str, **kwargs) -> TTSEngine:
    """
    工厂函数：根据名称获取 TTS 引擎实例
    
    Args:
        engine_name: 引擎名称 ('edge', 'coqui', 等)
        **kwargs: 引擎初始化参数
    
    Returns:
        TTSEngine 实例
    
    Raises:
        ValueError: 不支持的引擎名称
    """
    engines = {
        'edge': EdgeTTSEngine,
        # 未来可以添加更多引擎
        # 'coqui': CoquiTTSEngine,
        # 'paddlespeech': PaddleSpeechEngine,
    }
    
    engine_class = engines.get(engine_name.lower())
    if not engine_class:
        available = ', '.join(engines.keys())
        raise ValueError(f"不支持的引擎: {engine_name}. 可用引擎: {available}")
    
    return engine_class(**kwargs)

