#!/usr/bin/env python3
"""
PDF工具主程序
提供命令行界面来执行各种PDF操作
"""
import argparse
import os
import sys

# 导入PDF工具模块
try:
    from pdf_tools.merge import merge_pdfs, merge_pdfs_from_directory
    from pdf_tools.split import split_pdf, split_pdf_by_page_ranges
    from pdf_tools.convert import pdf_to_images, pdf_to_word, pdf_to_text
    from pdf_tools.utils import get_pdf_info, list_pdf_files, validate_pdf_file
except ImportError as e:
    print(f"导入PDF工具模块失败: {e}")
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description='PDF处理工具')
    parser.add_argument('--merge', nargs='+', help='合并PDF文件，提供输入文件路径列表')
    parser.add_argument('--merge-dir', help='从目录中合并所有PDF文件')
    parser.add_argument('--split', help='拆分PDF文件')
    parser.add_argument('--split-pages', type=int, default=1, help='每个输出文件的页数（默认为1）')
    parser.add_argument('--split-ranges', nargs='+', help='按页面范围拆分PDF，格式如 "1-5 10-15"')
    parser.add_argument('--to-images', help='转换PDF为图片')
    parser.add_argument('--to-word', help='转换PDF为Word文档')
    parser.add_argument('--to-text', help='转换PDF为文本文件')
    parser.add_argument('--info', help='获取PDF文件信息')
    parser.add_argument('--list', help='列出目录中的所有PDF文件')
    parser.add_argument('--validate', help='验证PDF文件是否有效')
    parser.add_argument('--output', help='指定输出文件路径')
    parser.add_argument('--gui', action='store_true', help='启动图形用户界面')

    args = parser.parse_args()

    # 处理合并操作
    if args.merge:
        output_path = args.output if args.output else input("请输入输出文件路径: ")
        if merge_pdfs(args.merge, output_path):
            print("PDF合并成功!")
        else:
            print("PDF合并失败!")

    # 处理从目录合并操作
    elif args.merge_dir:
        output_path = args.output if args.output else input("请输入输出文件路径: ")
        if merge_pdfs_from_directory(args.merge_dir, output_path):
            print("从目录合并PDF成功!")
        else:
            print("从目录合并PDF失败!")

    # 处理拆分操作
    elif args.split:
        output_dir = args.output if args.output else input("请输入输出目录路径: ")
        if split_pdf(args.split, output_dir, args.split_pages):
            print("PDF拆分成功!")
        else:
            print("PDF拆分失败!")

    # 处理按范围拆分操作
    elif args.split_ranges and args.split:
        output_dir = args.output if args.output else input("请输入输出目录路径: ")
        page_ranges = []
        for range_str in args.split_ranges:
            start, end = map(int, range_str.split('-'))
            page_ranges.append((start, end))
        if split_pdf_by_page_ranges(args.split, output_dir, page_ranges):
            print("按页面范围拆分PDF成功!")
        else:
            print("按页面范围拆分PDF失败!")

    # 处理转换为图片操作
    elif args.to_images:
        output_dir = args.output if args.output else input("请输入输出目录路径: ")
        if pdf_to_images(args.to_images, output_dir):
            print("PDF转图片成功!")
        else:
            print("PDF转图片失败!")

    # 处理转换为Word操作
    elif args.to_word:
        output_path = args.output if args.output else input("请输入输出Word文件路径: ")
        if pdf_to_word(args.to_word, output_path):
            print("PDF转Word成功!")
        else:
            print("PDF转Word失败!")

    # 处理转换为文本操作
    elif args.to_text:
        output_path = args.output if args.output else input("请输入输出文本文件路径: ")
        if pdf_to_text(args.to_text, output_path):
            print("PDF转文本成功!")
        else:
            print("PDF转文本失败!")

    # 处理获取信息操作
    elif args.info:
        info = get_pdf_info(args.info)
        if info:
            print("PDF文件信息:")
            for key, value in info.items():
                print(f"  {key}: {value}")
        else:
            print("无法获取PDF文件信息!")

    # 处理列出文件操作
    elif args.list:
        pdf_files = list_pdf_files(args.list)
        if pdf_files:
            print("PDF文件列表:")
            for file in pdf_files:
                print(f"  {file}")
        else:
            print("未找到PDF文件!")

    # 处理验证文件操作
    elif args.validate:
        if validate_pdf_file(args.validate):
            print("PDF文件有效!")
        else:
            print("PDF文件无效!")

    # 如果指定了GUI参数，启动图形界面
    elif args.gui:
        try:
            import tkinter as tk
            from pdf_gui import PDFToolGUI
            root = tk.Tk()
            app = PDFToolGUI(root)
            root.mainloop()
        except ImportError as e:
            print(f"无法启动图形界面: {e}")
            print("请确保安装了tkinter库")
            sys.exit(1)


if __name__ == "__main__":
    main()