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
python -m pip install -r requirements.txt
```

## 使用方法

### 图形界面
```bash
python pdf_gui.py
```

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

## 打包 Windows EXE

在 Windows 10/11 64 位系统上，使用 64 位 Python 创建独立构建环境。以下命令使用本机 Miniforge 的 Python；如果 Python 安装在其他位置，请替换第一行路径：

```powershell
& 'C:\Python\Miniforge3\python.exe' -m venv "$env:LOCALAPPDATA\PDF_slave-build-venv"
& "$env:LOCALAPPDATA\PDF_slave-build-venv\Scripts\python.exe" -m pip install -r .\requirements.txt pyinstaller
.\build_exe.ps1 -Mode OneDir
.\build_exe.ps1 -Mode OneFile
```

单目录调试版位于 `build\onedir\PDF_slave\`，单文件窗口版位于 `dist\PDF_slave.exe`。双击单文件版即可打开图形界面；命令行功能仍通过源码中的 `main.py` 使用。构建脚本默认查找上述独立环境，也可通过 `-PythonPath` 传入其他 64 位 Python 解释器。若 PowerShell 执行策略禁止本地脚本，请按所在环境的管理规定处理。

图片转换使用 `pypdfium2` 自带的 PDFium 动态库，目标电脑无需安装 Python、Conda 或 Poppler，也不需要联网。单文件版启动时会将内部依赖临时解包到系统临时目录；输出文件仍保存在用户选择的位置。向他人分发 EXE 时，请同时核对并履行 [pypdfium2 与 PDFium 的许可要求](https://pypdfium2.readthedocs.io/en/stable/readme.html#licensing)，包括所用发行包随附的第三方许可证。

## 项目结构

- `pdf_tools/` - PDF处理工具模块
  - `merge.py` - PDF合并功能
  - `split.py` - PDF拆分功能
  - `convert.py` - PDF转换功能
  - `utils.py` - 实用功能模块
- `main.py` - 主程序入口
- `pdf_gui.py` - 图形界面入口
- `build_exe.ps1` - Windows EXE 构建脚本
- `requirements.txt` - 项目依赖

## 依赖说明

- PyPDF2: PDF处理库
- pypdfium2 / PDFium: PDF转图片，无需外部 Poppler
- python-docx: Word文档处理库
- Pillow: 图片处理库

## 注意事项

1. 转 Word 和转文本仅提取 PDF 中已有的文本，不支持 OCR 或原版排版还原
2. 建议在虚拟环境中运行源码
3. 处理大文件时请注意内存使用情况