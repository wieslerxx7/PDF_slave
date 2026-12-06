#!/usr/bin/env python3
"""
PDF工具图形用户界面
使用tkinter创建直观易用的GUI界面
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import threading
from pathlib import Path

# 导入PDF工具模块
try:
    from pdf_tools.merge import merge_pdfs, merge_pdfs_from_directory
    from pdf_tools.split import split_pdf, split_pdf_by_page_ranges
    from pdf_tools.convert import pdf_to_images, pdf_to_word, pdf_to_text
    from pdf_tools.utils import get_pdf_info, list_pdf_files, validate_pdf_file
except ImportError as e:
    print(f"导入PDF工具模块失败: {e}")
    raise

class PDFToolGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF工具 - PDF_slave")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # 创建选项卡式界面
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 创建各个功能选项卡
        self.create_merge_tab()
        self.create_split_tab()
        self.create_convert_tab()
        self.create_info_tab()
        
        # 信息显示区域
        self.create_info_area()
        
        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("就绪")
        self.status_bar = tk.Label(root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def create_merge_tab(self):
        """创建合并选项卡"""
        merge_frame = ttk.Frame(self.notebook)
        self.notebook.add(merge_frame, text="合并PDF")
        
        # 文件选择区域
        file_frame = ttk.LabelFrame(merge_frame, text="选择PDF文件", padding=10)
        file_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # 多个文件输入框和浏览按钮
        self.merge_files = []
        self.file_entries = []
        
        for i in range(3):  # 默认显示3个文件输入框
            row_frame = ttk.Frame(file_frame)
            row_frame.pack(fill=tk.X, pady=2)
            
            entry = ttk.Entry(row_frame, width=50)
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
            self.file_entries.append(entry)
            
            browse_btn = ttk.Button(row_frame, text="浏览", command=lambda e=entry: self.browse_file(e))
            browse_btn.pack(side=tk.RIGHT)
            
            self.merge_files.append("")
        
        # 添加更多文件按钮
        add_btn = ttk.Button(file_frame, text="添加文件", command=self.add_merge_file)
        add_btn.pack(pady=5)
        
        # 输出路径
        output_frame = ttk.LabelFrame(merge_frame, text="输出设置", padding=10)
        output_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(output_frame, text="输出文件:").pack(anchor=tk.W)
        
        self.output_entry = ttk.Entry(output_frame, width=50)
        self.output_entry.pack(fill=tk.X, pady=5)
        
        output_browse_btn = ttk.Button(output_frame, text="浏览", command=self.browse_output)
        output_browse_btn.pack()
        
        # 执行按钮
        execute_frame = ttk.Frame(merge_frame)
        execute_frame.pack(pady=10)
        
        self.merge_execute_btn = ttk.Button(execute_frame, text="合并PDF", command=self.execute_merge)
        self.merge_execute_btn.pack()
    
    def create_split_tab(self):
        """创建拆分选项卡"""
        split_frame = ttk.Frame(self.notebook)
        self.notebook.add(split_frame, text="拆分PDF")
        
        # 输入文件
        input_frame = ttk.LabelFrame(split_frame, text="输入文件", padding=10)
        input_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(input_frame, text="选择PDF文件:").pack(anchor=tk.W)
        
        self.split_input_entry = ttk.Entry(input_frame, width=50)
        self.split_input_entry.pack(fill=tk.X, pady=5)
        
        input_browse_btn = ttk.Button(input_frame, text="浏览", command=lambda: self.browse_file(self.split_input_entry))
        input_browse_btn.pack()
        
        # 页面设置
        page_frame = ttk.LabelFrame(split_frame, text="拆分设置", padding=10)
        page_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(page_frame, text="每文件页数:").pack(anchor=tk.W)
        
        self.page_count_var = tk.StringVar(value="1")
        page_spin = ttk.Spinbox(page_frame, from_=1, to=100, width=10, textvariable=self.page_count_var)
        page_spin.pack(pady=5)
        
        # 输出目录
        output_dir_frame = ttk.LabelFrame(split_frame, text="输出目录", padding=10)
        output_dir_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(output_dir_frame, text="输出目录:").pack(anchor=tk.W)
        
        self.split_output_entry = ttk.Entry(output_dir_frame, width=50)
        self.split_output_entry.pack(fill=tk.X, pady=5)
        
        output_dir_browse_btn = ttk.Button(output_dir_frame, text="浏览", command=lambda: self.browse_directory(self.split_output_entry))
        output_dir_browse_btn.pack()
        
        # 执行按钮
        execute_frame = ttk.Frame(split_frame)
        execute_frame.pack(pady=10)
        
        self.split_execute_btn = ttk.Button(execute_frame, text="拆分PDF", command=self.execute_split)
        self.split_execute_btn.pack()
    
    def create_convert_tab(self):
        """创建转换选项卡"""
        convert_frame = ttk.Frame(self.notebook)
        self.notebook.add(convert_frame, text="转换PDF")
        
        # 输入文件
        input_frame = ttk.LabelFrame(convert_frame, text="输入文件", padding=10)
        input_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(input_frame, text="选择PDF文件:").pack(anchor=tk.W)
        
        self.convert_input_entry = ttk.Entry(input_frame, width=50)
        self.convert_input_entry.pack(fill=tk.X, pady=5)
        
        input_browse_btn = ttk.Button(input_frame, text="浏览", command=lambda: self.browse_file(self.convert_input_entry))
        input_browse_btn.pack()
        
        # 转换类型
        type_frame = ttk.LabelFrame(convert_frame, text="转换类型", padding=10)
        type_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.convert_type_var = tk.StringVar(value="word")
        
        ttk.Radiobutton(type_frame, text="转换为Word文档", variable=self.convert_type_var, value="word").pack(anchor=tk.W)
        ttk.Radiobutton(type_frame, text="转换为文本文件", variable=self.convert_type_var, value="text").pack(anchor=tk.W)
        ttk.Radiobutton(type_frame, text="转换为图片", variable=self.convert_type_var, value="images").pack(anchor=tk.W)
        
        # 输出设置
        output_frame = ttk.LabelFrame(convert_frame, text="输出设置", padding=10)
        output_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(output_frame, text="输出路径:").pack(anchor=tk.W)
        
        self.convert_output_entry = ttk.Entry(output_frame, width=50)
        self.convert_output_entry.pack(fill=tk.X, pady=5)
        
        output_browse_btn = ttk.Button(output_frame, text="浏览", command=self.browse_convert_output)
        output_browse_btn.pack()
        
        # 执行按钮
        execute_frame = ttk.Frame(convert_frame)
        execute_frame.pack(pady=10)
        
        self.convert_execute_btn = ttk.Button(execute_frame, text="转换PDF", command=self.execute_convert)
        self.convert_execute_btn.pack()
    
    def create_info_tab(self):
        """创建信息选项卡"""
        info_frame = ttk.Frame(self.notebook)
        self.notebook.add(info_frame, text="文件信息")
        
        # 输入文件
        input_frame = ttk.LabelFrame(info_frame, text="查看PDF信息", padding=10)
        input_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(input_frame, text="选择PDF文件:").pack(anchor=tk.W)
        
        self.info_input_entry = ttk.Entry(input_frame, width=50)
        self.info_input_entry.pack(fill=tk.X, pady=5)
        
        input_browse_btn = ttk.Button(input_frame, text="浏览", command=lambda: self.browse_file(self.info_input_entry))
        input_browse_btn.pack()
        
        # 显示信息按钮
        info_btn_frame = ttk.Frame(info_frame)
        info_btn_frame.pack(pady=10)
        
        self.info_execute_btn = ttk.Button(info_btn_frame, text="获取文件信息", command=self.get_pdf_info)
        self.info_execute_btn.pack()
        
        # 信息显示区域
        self.info_text = tk.Text(info_frame, height=20, width=80)
        self.info_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        scrollbar = ttk.Scrollbar(info_frame, orient="vertical", command=self.info_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.info_text.configure(yscrollcommand=scrollbar.set)
    
    def create_info_area(self):
        """创建信息显示区域"""
        info_frame = ttk.LabelFrame(self.root, text="操作信息", padding=10)
        info_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.info_display = tk.Text(info_frame, height=8, width=80)
        self.info_display.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(info_frame, orient="vertical", command=self.info_display.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.info_display.configure(yscrollcommand=scrollbar.set)
    
    def add_merge_file(self):
        """添加更多文件输入框"""
        if len(self.file_entries) < 10:  # 限制最多10个文件
            row_frame = ttk.Frame(self.notebook.winfo_children()[0])  # 获取第一个选项卡的框架
            row_frame.pack(fill=tk.X, pady=2)
            
            entry = ttk.Entry(row_frame, width=50)
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
            self.file_entries.append(entry)
            
            browse_btn = ttk.Button(row_frame, text="浏览", command=lambda e=entry: self.browse_file(e))
            browse_btn.pack(side=tk.RIGHT)
    
    def browse_file(self, entry_widget):
        """浏览文件"""
        file_path = filedialog.askopenfilename(
            title="选择PDF文件",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        if file_path:
            entry_widget.delete(0, tk.END)
            entry_widget.insert(0, file_path)
    
    def browse_directory(self, entry_widget):
        """浏览目录"""
        directory = filedialog.askdirectory(title="选择输出目录")
        if directory:
            entry_widget.delete(0, tk.END)
            entry_widget.insert(0, directory)
    
    def browse_output(self):
        """浏览输出文件"""
        file_path = filedialog.asksaveasfilename(
            title="保存合并后的PDF文件",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        if file_path:
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, file_path)
    
    def browse_convert_output(self):
        """浏览转换输出文件"""
        if self.convert_type_var.get() == "word":
            file_path = filedialog.asksaveasfilename(
                title="保存Word文档",
                defaultextension=".docx",
                filetypes=[("Word files", "*.docx"), ("All files", "*.*")]
            )
        elif self.convert_type_var.get() == "text":
            file_path = filedialog.asksaveasfilename(
                title="保存文本文件",
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
        else:  # images
            directory = filedialog.askdirectory(title="选择输出目录")
            if directory:
                self.convert_output_entry.delete(0, tk.END)
                self.convert_output_entry.insert(0, directory)
            return
        
        if file_path:
            self.convert_output_entry.delete(0, tk.END)
            self.convert_output_entry.insert(0, file_path)
    
    def execute_merge(self):
        """执行合并操作"""
        def run_merge():
            try:
                # 收集输入文件路径
                input_files = []
                for entry in self.file_entries:
                    file_path = entry.get().strip()
                    if file_path and os.path.exists(file_path):
                        input_files.append(file_path)
                
                if not input_files:
                    self.update_info("请至少选择一个PDF文件")
                    return
                
                output_file = self.output_entry.get().strip()
                if not output_file:
                    self.update_info("请输入输出文件路径")
                    return
                
                # 执行合并
                self.update_info(f"正在合并 {len(input_files)} 个文件...")
                
                if merge_pdfs(input_files, output_file):
                    self.update_info(f"PDF合并成功！输出文件: {output_file}")
                    messagebox.showinfo("成功", f"PDF合并成功！\n输出文件: {output_file}")
                else:
                    self.update_info("PDF合并失败！")
                    messagebox.showerror("错误", "PDF合并失败！")
                    
            except Exception as e:
                self.update_info(f"合并过程中出错: {str(e)}")
                messagebox.showerror("错误", f"合并过程中出错: {str(e)}")
        
        # 在新线程中运行，避免GUI冻结
        thread = threading.Thread(target=run_merge)
        thread.daemon = True
        thread.start()
    
    def execute_split(self):
        """执行拆分操作"""
        def run_split():
            try:
                input_file = self.split_input_entry.get().strip()
                if not input_file or not os.path.exists(input_file):
                    self.update_info("请选择有效的输入文件")
                    return
                
                output_dir = self.split_output_entry.get().strip()
                if not output_dir:
                    self.update_info("请输入输出目录")
                    return
                
                page_count = int(self.page_count_var.get())
                
                self.update_info(f"正在拆分PDF文件...")
                
                # 执行拆分
                result = split_pdf(input_file, output_dir, page_count)
                
                if result:
                    self.update_info(f"PDF拆分成功！输出文件数量: {len(result)}")
                    messagebox.showinfo("成功", f"PDF拆分成功！\n输出文件数量: {len(result)}")
                else:
                    self.update_info("PDF拆分失败！")
                    messagebox.showerror("错误", "PDF拆分失败！")
                    
            except Exception as e:
                self.update_info(f"拆分过程中出错: {str(e)}")
                messagebox.showerror("错误", f"拆分过程中出错: {str(e)}")
        
        # 在新线程中运行，避免GUI冻结
        thread = threading.Thread(target=run_split)
        thread.daemon = True
        thread.start()
    
    def execute_convert(self):
        """执行转换操作"""
        def run_convert():
            try:
                input_file = self.convert_input_entry.get().strip()
                if not input_file or not os.path.exists(input_file):
                    self.update_info("请选择有效的输入文件")
                    return
                
                output_path = self.convert_output_entry.get().strip()
                if not output_path:
                    self.update_info("请输入输出路径")
                    return
                
                convert_type = self.convert_type_var.get()
                
                self.update_info(f"正在转换PDF文件...")
                
                # 执行转换
                result = False
                if convert_type == "word":
                    result = pdf_to_word(input_file, output_path)
                elif convert_type == "text":
                    result = pdf_to_text(input_file, output_path)
                else:  # images
                    result = pdf_to_images(input_file, output_path)
                
                if result:
                    self.update_info(f"PDF转换成功！输出文件: {output_path}")
                    messagebox.showinfo("成功", f"PDF转换成功！\n输出文件: {output_path}")
                else:
                    self.update_info("PDF转换失败！")
                    messagebox.showerror("错误", "PDF转换失败！")
                    
            except Exception as e:
                self.update_info(f"转换过程中出错: {str(e)}")
                messagebox.showerror("错误", f"转换过程中出错: {str(e)}")
        
        # 在新线程中运行，避免GUI冻结
        thread = threading.Thread(target=run_convert)
        thread.daemon = True
        thread.start()
    
    def get_pdf_info(self):
        """获取PDF信息"""
        try:
            input_file = self.info_input_entry.get().strip()
            if not input_file or not os.path.exists(input_file):
                self.update_info("请选择有效的输入文件")
                return
            
            info = get_pdf_info(input_file)
            if info:
                self.info_text.delete(1.0, tk.END)
                self.info_text.insert(tk.END, "PDF文件信息:\n")
                self.info_text.insert(tk.END, "=" * 50 + "\n")
                for key, value in info.items():
                    self.info_text.insert(tk.END, f"{key}: {value}\n")
            else:
                self.update_info("无法获取PDF文件信息！")
                
        except Exception as e:
            self.update_info(f"获取信息过程中出错: {str(e)}")
            messagebox.showerror("错误", f"获取信息过程中出错: {str(e)}")
    
    def update_info(self, message):
        """更新信息显示"""
        self.info_display.insert(tk.END, f"{message}\n")
        self.info_display.see(tk.END)
        self.status_var.set(message)

def main():
    root = tk.Tk()
    app = PDFToolGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()