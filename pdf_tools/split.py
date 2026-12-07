"""
PDF拆分功能模块
"""
import os
from PyPDF2 import PdfReader, PdfWriter


def split_pdf(input_path, output_dir, pages_per_file=1, *, raise_errors=False):
    """
    拆分PDF文件
    
    Args:
        input_path (str): 输入PDF文件路径
        output_dir (str): 输出目录路径
        pages_per_file (int): 每个输出文件的页数，默认为1
    
    Returns:
        list: 输出文件路径列表
    """
    try:
        # 确保输出目录存在
        os.makedirs(output_dir, exist_ok=True)
        
        reader = PdfReader(input_path)
        total_pages = len(reader.pages)
        
        output_files = []
        
        for i in range(0, total_pages, pages_per_file):
            writer = PdfWriter()
            
            # 添加页面到输出文件
            end_page = min(i + pages_per_file, total_pages)
            for page_num in range(i, end_page):
                writer.add_page(reader.pages[page_num])
            
            # 生成输出文件名
            filename = f"split_{i//pages_per_file + 1:03d}.pdf"
            output_path = os.path.join(output_dir, filename)
            
            # 写入文件
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            output_files.append(output_path)
        
        return output_files
        
    except Exception as e:
        if raise_errors:
            raise
        print(f"拆分PDF时出错: {str(e)}")
        return []


def split_pdf_by_page_ranges(input_path, output_dir, page_ranges):
    """
    根据指定的页面范围拆分PDF
    
    Args:
        input_path (str): 输入PDF文件路径
        output_dir (str): 输出目录路径
        page_ranges (list): 页面范围列表，如 [(1, 5), (10, 15)]
    
    Returns:
        list: 输出文件路径列表
    """
    try:
        # 确保输出目录存在
        os.makedirs(output_dir, exist_ok=True)
        
        reader = PdfReader(input_path)
        total_pages = len(reader.pages)
        output_files = []
        
        for i, (start_page, end_page) in enumerate(page_ranges):
            # 调整页面索引（从0开始）
            start_idx = max(0, start_page - 1)
            end_idx = min(total_pages, end_page)
            
            if start_idx >= end_idx:
                continue
                
            writer = PdfWriter()
            
            # 添加指定范围的页面
            for page_num in range(start_idx, end_idx):
                writer.add_page(reader.pages[page_num])
            
            # 生成输出文件名
            filename = f"range_{i+1:03d}.pdf"
            output_path = os.path.join(output_dir, filename)
            
            # 写入文件
            with open(output_path, 'wb') as output_file:
                writer.write(output_file)
            
            output_files.append(output_path)
        
        return output_files
        
    except Exception as e:
        print(f"按页面范围拆分PDF时出错: {str(e)}")
        return []