"""
PDF转换功能模块
"""
import os
from pathlib import Path
try:
    from pdf2image import convert_from_path
    import docx
    from PyPDF2 import PdfReader
except ImportError as e:
    print(f"缺少必要的依赖库: {str(e)}")
    print("请运行: pip install pdf2image python-docx PyPDF2")

def pdf_to_images(input_path, output_dir, dpi=200, fmt='png'):
    """
    将PDF转换为图片
    
    Args:
        input_path (str): 输入PDF文件路径
        output_dir (str): 输出目录路径
        dpi (int): 图片分辨率，默认为200
        fmt (str): 图片格式，默认为'png'
    
    Returns:
        list: 输出图片文件路径列表
    """
    try:
        # 确保输出目录存在
        os.makedirs(output_dir, exist_ok=True)
        
        # 转换PDF为图片
        images = convert_from_path(
            input_path, 
            dpi=dpi, 
            output_folder=output_dir,
            fmt=fmt,
            output_file=f"page",
            first_page=1,
            last_page=None
        )
        
        # 保存图片文件
        output_files = []
        for i, image in enumerate(images):
            filename = f"page_{i+1:03d}.{fmt}"
            output_path = os.path.join(output_dir, filename)
            image.save(output_path, fmt.upper())
            output_files.append(output_path)
        
        return output_files
        
    except Exception as e:
        print(f"转换PDF为图片时出错: {str(e)}")
        return []


def pdf_to_word(input_path, output_path):
    """
    将PDF转换为Word文档
    
    Args:
        input_path (str): 输入PDF文件路径
        output_path (str): 输出Word文档路径
    
    Returns:
        bool: 转换是否成功
    """
    try:
        # 读取PDF内容
        reader = PdfReader(input_path)
        text_content = ""
        
        for page in reader.pages:
            text_content += page.extract_text() + "\n"
        
        # 创建Word文档
        doc = docx.Document()
        doc.add_paragraph(text_content)
        
        # 保存Word文档
        doc.save(output_path)
        return True
        
    except Exception as e:
        print(f"转换PDF为Word时出错: {str(e)}")
        return False


def pdf_to_text(input_path, output_path):
    """
    将PDF转换为纯文本
    
    Args:
        input_path (str): 输入PDF文件路径
        output_path (str): 输出文本文件路径
    
    Returns:
        bool: 转换是否成功
    """
    try:
        # 读取PDF内容
        reader = PdfReader(input_path)
        text_content = ""
        
        for page in reader.pages:
            text_content += page.extract_text() + "\n"
        
        # 保存文本文件
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text_content)
        
        return True
        
    except Exception as e:
        print(f"转换PDF为文本时出错: {str(e)}")
        return False