"""
文本处理工具
用于长文本分段、音频合并等功能
"""

import os
import re
from typing import List
from pydub import AudioSegment


def split_text(text: str, max_length: int = 3000) -> List[str]:
    """
    将长文本分割成多个段落
    
    Args:
        text: 要分割的文本
        max_length: 每段最大字符数
    
    Returns:
        分割后的文本列表
    """
    # 如果文本长度小于最大长度，直接返回
    if len(text) <= max_length:
        return [text]
    
    # 按段落分割（保留换行符）
    paragraphs = text.split('\n')
    
    segments = []
    current_segment = ""
    
    for paragraph in paragraphs:
        # 如果当前段落本身就超过最大长度，需要进一步分割
        if len(paragraph) > max_length:
            # 先保存当前累积的片段
            if current_segment:
                segments.append(current_segment.strip())
                current_segment = ""
            
            # 按句子分割长段落
            sentences = re.split(r'([。！？；.!?;])', paragraph)
            
            # 重新组合句子和标点
            combined_sentences = []
            for i in range(0, len(sentences) - 1, 2):
                if i + 1 < len(sentences):
                    combined_sentences.append(sentences[i] + sentences[i + 1])
                else:
                    combined_sentences.append(sentences[i])
            
            # 如果还有剩余的部分（没有标点结尾）
            if len(sentences) % 2 == 1:
                combined_sentences.append(sentences[-1])
            
            # 将句子组合成段落
            for sentence in combined_sentences:
                if len(current_segment) + len(sentence) <= max_length:
                    current_segment += sentence
                else:
                    if current_segment:
                        segments.append(current_segment.strip())
                    current_segment = sentence
            
            if current_segment:
                segments.append(current_segment.strip())
                current_segment = ""
        else:
            # 检查添加这个段落是否会超过最大长度
            if len(current_segment) + len(paragraph) + 1 <= max_length:
                if current_segment:
                    current_segment += "\n" + paragraph
                else:
                    current_segment = paragraph
            else:
                # 保存当前片段，开始新片段
                if current_segment:
                    segments.append(current_segment.strip())
                current_segment = paragraph
    
    # 添加最后一个片段
    if current_segment:
        segments.append(current_segment.strip())
    
    # 过滤空片段
    segments = [s for s in segments if s.strip()]
    
    return segments


def merge_audio_files(audio_files: List[str], output_file: str, delete_source: bool = True) -> None:
    """
    合并多个音频文件
    
    Args:
        audio_files: 要合并的音频文件路径列表
        output_file: 输出文件路径
        delete_source: 是否删除源文件
    
    Raises:
        Exception: 合并失败时抛出异常
    """
    if not audio_files:
        raise ValueError("没有要合并的音频文件")
    
    if len(audio_files) == 1:
        # 只有一个文件，直接重命名或复制
        if audio_files[0] != output_file:
            os.rename(audio_files[0], output_file)
        return
    
    try:
        # 加载第一个音频文件
        combined = AudioSegment.from_file(audio_files[0])
        
        # 依次添加其他音频文件
        for audio_file in audio_files[1:]:
            audio = AudioSegment.from_file(audio_file)
            combined += audio
        
        # 导出合并后的音频
        combined.export(output_file, format=os.path.splitext(output_file)[1][1:])
        
        # 删除源文件
        if delete_source:
            for audio_file in audio_files:
                try:
                    if os.path.exists(audio_file) and audio_file != output_file:
                        os.remove(audio_file)
                except Exception as e:
                    print(f"警告: 无法删除临时文件 {audio_file}: {e}")
                    
    except Exception as e:
        raise Exception(f"音频合并失败: {str(e)}")


def validate_text_file(file_path: str) -> str:
    """
    验证并读取文本文件
    
    Args:
        file_path: 文本文件路径
    
    Returns:
        文件内容
    
    Raises:
        FileNotFoundError: 文件不存在
        ValueError: 文件为空或不是文本文件
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"文件不存在: {file_path}")
    
    if not os.path.isfile(file_path):
        raise ValueError(f"不是一个文件: {file_path}")
    
    # 尝试读取文件
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except UnicodeDecodeError:
        # 尝试其他编码
        try:
            with open(file_path, 'r', encoding='gbk') as f:
                content = f.read()
        except Exception as e:
            raise ValueError(f"无法读取文件（编码错误）: {e}")
    except Exception as e:
        raise ValueError(f"读取文件失败: {e}")
    
    if not content.strip():
        raise ValueError("文件内容为空")
    
    return content

