# PDF_slave

一个功能强大的PDF处理工具，提供合并、拆分、转换等功能，无需WPS会员即可使用。

## 功能特性

- PDF合并：将多个PDF文件合并为一个
- PDF拆分：按页数或页面范围拆分PDF文件
- PDF转图片：将PDF转换为高质量图片
- PDF转Word：将PDF转换为Word文档
- PDF转文本：提取PDF中的文本内容
- PDF信息查看：获取PDF文件的元数据信息
- 文件验证：检查PDF文件是否有效

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 合并PDF文件
```bash
python main.py --merge file1.pdf file2.pdf file3.pdf --output merged.pdf
```

### 从目录合并PDF文件
```bash
python main.py --merge-dir /path/to/pdf/directory --output merged.pdf
```

### 拆分PDF文件
```bash
python main.py --split document.pdf --split-pages 5 --output-dir ./output/
```

### 转换PDF为Word文档
```bash
python main.py --to-word document.pdf --output output.docx
```

### 获取PDF信息
```bash
python main.py --info document.pdf
```

## 项目结构

- `pdf_tools/` - PDF处理工具模块
  - `merge.py` - PDF合并功能
  - `split.py` - PDF拆分功能
  - `convert.py` - PDF转换功能
  - `utils.py` - 实用功能模块
- `main.py` - 主程序入口
- `requirements.txt` - 项目依赖

## 依赖说明

- PyPDF2: PDF处理库
- pdf2image: PDF转图片库
- python-docx: Word文档处理库
- Pillow: 图片处理库

## 注意事项

1. 部分功能需要安装额外的系统依赖（如poppler）
2. 建议在虚拟环境中运行项目
3. 处理大文件时请注意内存使用情况