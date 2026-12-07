"""
PDF工具包实用功能模块
"""
import os
from PyPDF2 import PdfReader
from pathlib import Path


def get_pdf_info(input_path, *, raise_errors=False):
    """
    获取PDF文件信息
    
    Args:
        input_path (str): PDF文件路径
    
    Returns:
        dict: 包含PDF信息的字典
    """
    try:
        reader = PdfReader(input_path)
        info = {
            'title': reader.metadata.get('/Title', 'N/A') if reader.metadata else 'N/A',
            'author': reader.metadata.get('/Author', 'N/A') if reader.metadata else 'N/A',
            'subject': reader.metadata.get('/Subject', 'N/A') if reader.metadata else 'N/A',
            'creator': reader.metadata.get('/Creator', 'N/A') if reader.metadata else 'N/A',
            'producer': reader.metadata.get('/Producer', 'N/A') if reader.metadata else 'N/A',
            'creation_date': reader.metadata.get('/CreationDate', 'N/A') if reader.metadata else 'N/A',
            'modification_date': reader.metadata.get('/ModDate', 'N/A') if reader.metadata else 'N/A',
            'number_of_pages': len(reader.pages),
            'file_size': os.path.getsize(input_path)
        }
        return info
    except Exception as e:
        if raise_errors:
            raise
        print(f"获取PDF信息时出错: {str(e)}")
        return {}


def list_pdf_files(directory, pattern="*.pdf"):
    """
    列出目录中的所有PDF文件
    
    Args:
        directory (str): 目录路径
        pattern (str): 文件匹配模式，默认为"*.pdf"
    
    Returns:
        list: PDF文件路径列表
    """
    try:
        pdf_files = list(Path(directory).glob(pattern))
        return [str(f) for f in pdf_files]
    except Exception as e:
        print(f"列出PDF文件时出错: {str(e)}")
        return []


def validate_pdf_file(input_path):
    """
    验证PDF文件是否有效
    
    Args:
        input_path (str): PDF文件路径
    
    Returns:
        bool: 文件是否有效
    """
    try:
        if not os.path.exists(input_path):
            return False
            
        if not input_path.lower().endswith('.pdf'):
            return False
            
        reader = PdfReader(input_path)
        return len(reader.pages) > 0
    except Exception as e:
        print(f"验证PDF文件时出错: {str(e)}")
        return False