import tempfile
import threading
import time
import tkinter as tk
import unittest
from pathlib import Path
from unittest.mock import patch

from docx import Document
from PyPDF2 import PdfReader, PdfWriter
from pdf_gui import PDFToolGUI, messagebox


class GUIWorkerTests(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError as error:
            self.skipTest(f"Tk unavailable: {error}")
        self.root.withdraw()
        self.app = PDFToolGUI(self.root)

    def tearDown(self):
        if hasattr(self, 'root'):
            self.app._on_close()

    def wait_for_worker(self):
        deadline = time.monotonic() + 5
        while self.app.busy and time.monotonic() < deadline:
            self.root.update()
        self.assertFalse(self.app.busy, '后台任务未在 5 秒内完成')

    def test_image_conversion_updates_tk_on_main_thread(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / '样本.pdf'
            writer = PdfWriter()
            writer.add_blank_page(width=72, height=72)
            with input_path.open('wb') as output_file:
                writer.write(output_file)

            output_dir = Path(temp_dir) / '图片'
            self.app.convert_input_entry.insert(0, str(input_path))
            self.app.convert_output_entry.insert(0, str(output_dir))
            self.app.convert_type_var.set('images')

            main_thread = threading.get_ident()
            original_update = self.app.update_info

            def update_info(message):
                self.assertEqual(threading.get_ident(), main_thread)
                original_update(message)

            self.app.update_info = update_info
            with patch.object(messagebox, 'showinfo') as success, patch.object(messagebox, 'showerror') as failure:
                self.app.execute_convert()
                self.wait_for_worker()

            success.assert_called_once()
            failure.assert_not_called()
            self.assertTrue((output_dir / 'page_001.png').is_file())

    def test_invalid_pdf_shows_error_details(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / 'invalid.pdf'
            input_path.write_bytes(b'not a PDF')
            self.app.convert_input_entry.insert(0, str(input_path))
            self.app.convert_output_entry.insert(0, str(Path(temp_dir) / 'images'))
            self.app.convert_type_var.set('images')

            with patch.object(messagebox, 'showinfo') as success, patch.object(messagebox, 'showerror') as failure:
                self.app.execute_convert()
                self.wait_for_worker()

            success.assert_not_called()
            failure.assert_called_once()
            self.assertIn('操作失败:', failure.call_args.args[1])
            self.assertNotIn('没有生成输出', failure.call_args.args[1])

    def test_merge_split_word_text_and_info(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / '测试 文档.pdf'
            writer = PdfWriter()
            writer.add_blank_page(width=72, height=72)
            writer.add_blank_page(width=72, height=72)
            with input_path.open('wb') as output_file:
                writer.write(output_file)

            merged = Path(temp_dir) / 'merged.pdf'
            self.app.file_entries[0].insert(0, str(input_path))
            self.app.file_entries[1].insert(0, str(input_path))
            self.app.output_entry.insert(0, str(merged))

            with patch.object(messagebox, 'showinfo') as success, patch.object(messagebox, 'showerror') as failure:
                self.app.execute_merge()
                self.wait_for_worker()
                self.assertEqual(len(PdfReader(merged).pages), 4)

                split_dir = Path(temp_dir) / 'split'
                self.app.split_input_entry.insert(0, str(merged))
                self.app.split_output_entry.insert(0, str(split_dir))
                self.app.page_count_var.set('2')
                self.app.execute_split()
                self.wait_for_worker()
                self.assertEqual(len(list(split_dir.glob('split_*.pdf'))), 2)

                self.app.convert_input_entry.insert(0, str(input_path))
                word_path = Path(temp_dir) / 'output.docx'
                self.app.convert_output_entry.insert(0, str(word_path))
                self.app.execute_convert()
                self.wait_for_worker()
                self.assertTrue(Document(word_path).paragraphs)

                text_path = Path(temp_dir) / 'output.txt'
                self.app.convert_output_entry.delete(0, tk.END)
                self.app.convert_output_entry.insert(0, str(text_path))
                self.app.convert_type_var.set('text')
                self.app.execute_convert()
                self.wait_for_worker()
                self.assertTrue(text_path.is_file())

                self.app.info_input_entry.insert(0, str(input_path))
                self.app.get_pdf_info()
                self.assertIn('number_of_pages: 2', self.app.info_text.get('1.0', tk.END))
                self.assertEqual(success.call_count, 4)
                failure.assert_not_called()


if __name__ == '__main__':
    unittest.main()