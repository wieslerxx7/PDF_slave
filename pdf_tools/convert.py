"""
PDF转换功能模块
"""
import os
try:
    import pypdfium2 as pdfium
    import docx
    from PyPDF2 import PdfReader
except ImportError as e:
    print(f"缺少必要的依赖库: {str(e)}")
    print("请运行: python -m pip install -r requirements.txt")

def pdf_to_images(input_path, output_dir, dpi=200, fmt='png', *, raise_errors=False):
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
        
        output_files = []
        with pdfium.PdfDocument(input_path) as document:
            for page_number in range(len(document)):
                page = document[page_number]
                try:
                    bitmap = page.render(scale=dpi / 72)
                    try:
                        filename = f"page_{page_number+1:03d}.{fmt}"
                        output_path = os.path.join(output_dir, filename)
                        image = bitmap.to_pil()
                        try:
                            image.save(output_path, fmt.upper())
                        finally:
                            image.close()
                    finally:
                        bitmap.close()
                finally:
                    page.close()
                output_files.append(output_path)
        
        return output_files
        
    except Exception as e:
        if raise_errors:
            raise
        print(f"转换PDF为图片时出错: {str(e)}")
        return []


def pdf_to_word(input_path, output_path, *, raise_errors=False):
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
        if raise_errors:
            raise
        print(f"转换PDF为Word时出错: {str(e)}")
        return False


def pdf_to_text(input_path, output_path, *, raise_errors=False):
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
        if raise_errors:
            raise
        print(f"转换PDF为文本时出错: {str(e)}")
        return False