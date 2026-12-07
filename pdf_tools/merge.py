"""
PDF合并功能模块
"""
import os
from PyPDF2 import PdfMerger
from pathlib import Path


def merge_pdfs(input_paths, output_path, *, raise_errors=False):
    """
    合并多个PDF文件
    
    Args:
        input_paths (list): 输入PDF文件路径列表
        output_path (str): 输出PDF文件路径
    
    Returns:
        bool: 合并是否成功
    """
    try:
        merger = PdfMerger()
        
        # 添加所有PDF文件
        for path in input_paths:
            if os.path.exists(path):
                merger.append(path)
            else:
                raise FileNotFoundError(f"文件不存在: {path}")
        
        # 写入合并后的PDF
        with open(output_path, 'wb') as output_file:
            merger.write(output_file)
        
        merger.close()
        return True
        
    except Exception as e:
        if raise_errors:
            raise
        print(f"合并PDF时出错: {str(e)}")
        return False


def merge_pdfs_from_directory(input_dir, output_path, pattern="*.pdf"):
    """
    从目录中合并所有PDF文件
    
    Args:
        input_dir (str): 输入目录路径
        output_path (str): 输出PDF文件路径
        pattern (str): 文件匹配模式，默认为"*.pdf"
    
    Returns:
        bool: 合并是否成功
    """
    try:
        # 获取目录中的所有PDF文件
        pdf_files = list(Path(input_dir).glob(pattern))
        pdf_files.sort()  # 按文件名排序
        
        if not pdf_files:
            print("在指定目录中未找到PDF文件")
            return False
            
        input_paths = [str(f) for f in pdf_files]
        return merge_pdfs(input_paths, output_path)
        
    except Exception as e:
        print(f"从目录合并PDF时出错: {str(e)}")
        return False