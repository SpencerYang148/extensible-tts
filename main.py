#!/usr/bin/env python3
"""
TTS 文本转语音工具 - 命令行入口
支持多种 TTS 引擎和长文本处理
"""

import asyncio
import os
import sys
from datetime import datetime
from pathlib import Path
import click

from tts_engine import get_engine
from utils import split_text, merge_audio_files, validate_text_file


def generate_output_filename(input_file: str, output_dir: str) -> str:
    """
    生成输出文件名
    
    Args:
        input_file: 输入文件路径
        output_dir: 输出目录
    
    Returns:
        输出文件完整路径
    """
    # 获取输入文件名（不含扩展名）
    input_name = Path(input_file).stem
    
    # 生成时间戳
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # 生成输出文件名
    output_filename = f"{input_name}_{timestamp}.mp3"
    
    return os.path.join(output_dir, output_filename)


async def process_tts(
    text: str,
    output_file: str,
    engine_name: str = 'edge',
    voice: str = None,
    max_segment_length: int = 3000
) -> None:
    """
    处理 TTS 转换
    
    Args:
        text: 要转换的文本
        output_file: 输出文件路径
        engine_name: TTS 引擎名称
        voice: 语音名称
        max_segment_length: 最大段落长度
    """
    # 获取 TTS 引擎
    engine = get_engine(engine_name, voice=voice)
    
    click.echo(f"\n使用引擎: {engine.name}")
    click.echo(f"使用语音: {engine.voice}")
    
    if engine.requires_network:
        click.echo("⚠️  此引擎需要网络连接")
    
    # 分割文本
    segments = split_text(text, max_segment_length)
    total_segments = len(segments)
    
    click.echo(f"\n文本已分割为 {total_segments} 段")
    click.echo(f"总字符数: {len(text)}\n")
    
    # 如果只有一段，直接合成
    if total_segments == 1:
        click.echo("开始合成...")
        
        def progress_callback(current, total, message):
            click.echo(f"  {message}")
        
        await engine.synthesize(segments[0], output_file, progress_callback)
        click.echo(f"\n✅ 完成！音频已保存到: {output_file}")
        return
    
    # 多段处理
    temp_files = []
    output_dir = os.path.dirname(output_file)
    
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        # 逐段合成
        for i, segment in enumerate(segments, 1):
            click.echo(f"[{i}/{total_segments}] 正在合成第 {i} 段 ({len(segment)} 字符)...")
            
            # 生成临时文件名
            temp_file = os.path.join(output_dir, f"temp_segment_{i}.mp3")
            temp_files.append(temp_file)
            
            # 合成音频
            await engine.synthesize(segment, temp_file)
            
            click.echo(f"  ✓ 第 {i} 段完成")
        
        # 合并音频文件
        click.echo(f"\n正在合并 {total_segments} 个音频片段...")
        try:
            merge_audio_files(temp_files, output_file, delete_source=True)
            click.echo(f"\n✅ 完成！音频已保存到: {output_file}")
        except Exception as merge_error:
            # 合并失败，保留临时文件
            click.echo(f"\n⚠️  音频合并失败: {str(merge_error)}", err=True)
            click.echo(f"\n💾 已保留 {len(temp_files)} 个音频片段文件:", err=True)
            for temp_file in temp_files:
                if os.path.exists(temp_file):
                    click.echo(f"  - {temp_file}", err=True)
            click.echo(f"\n💡 提示: 请安装 ffmpeg 后手动合并这些文件", err=True)
            click.echo(f"   安装命令: brew install ffmpeg", err=True)
            raise
        
    except Exception as e:
        # 只在生成音频片段时出错才清理
        if "合并失败" not in str(e):
            click.echo(f"\n❌ 错误: {str(e)}", err=True)
            click.echo(f"\n🧹 清理临时文件...", err=True)
            for temp_file in temp_files:
                if os.path.exists(temp_file):
                    try:
                        os.remove(temp_file)
                    except:
                        pass
        raise


@click.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('-o', '--output', 'output_file', type=click.Path(), 
              help='输出文件路径（默认在 output 目录下自动生成）')
@click.option('--output-dir', type=click.Path(), default='output',
              help='输出目录（默认: output）')
@click.option('--engine', type=str, default='edge',
              help='TTS 引擎 (默认: edge)')
@click.option('--voice', type=str, default=None,
              help='语音名称（不指定则使用引擎默认语音）')
@click.option('--max-length', type=int, default=3000,
              help='每段最大字符数（默认: 3000）')
@click.option('--list-voices', is_flag=True,
              help='列出可用的语音')
def main(input_file, output_file, output_dir, engine, voice, max_length, list_voices):
    """
    TTS 文本转语音工具
    
    将文本文件转换为语音文件。支持长文本自动分段处理。
    
    示例:
    
        python main.py input.txt
        
        python main.py input.txt -o output.mp3
        
        python main.py input.txt --voice zh-CN-XiaoyiNeural
        
        python main.py input.txt --engine edge --list-voices
    """
    try:
        # 如果只是列出语音
        if list_voices:
            engine_instance = get_engine(engine)
            click.echo(f"\n{engine_instance.name} 支持的语音:\n")
            for v in engine_instance.get_supported_voices():
                click.echo(f"  - {v}")
            click.echo()
            return
        
        # 读取输入文件
        click.echo(f"正在读取文件: {input_file}")
        text = validate_text_file(input_file)
        
        # 确定输出文件路径
        if not output_file:
            os.makedirs(output_dir, exist_ok=True)
            output_file = generate_output_filename(input_file, output_dir)
        else:
            # 确保输出目录存在
            output_parent = os.path.dirname(output_file)
            if output_parent:
                os.makedirs(output_parent, exist_ok=True)
        
        # 执行 TTS 转换
        asyncio.run(process_tts(
            text=text,
            output_file=output_file,
            engine_name=engine,
            voice=voice,
            max_segment_length=max_length
        ))
        
    except KeyboardInterrupt:
        click.echo("\n\n⚠️  用户中断", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"\n❌ 错误: {str(e)}", err=True)
        sys.exit(1)


if __name__ == '__main__':
    main()

