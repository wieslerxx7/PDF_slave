import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image
from PyPDF2 import PdfWriter
from pdf_tools import convert


class ImageConversionTests(unittest.TestCase):
    def test_two_pages_render_at_requested_resolution(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / '输入 文档.pdf'
            output_dir = Path(temp_dir) / '输出 图片'
            writer = PdfWriter()
            writer.add_blank_page(width=72, height=144)
            writer.add_blank_page(width=144, height=72)
            with input_path.open('wb') as output_file:
                writer.write(output_file)

            result = convert.pdf_to_images(str(input_path), str(output_dir), dpi=144)

            self.assertEqual([Path(path).name for path in result], ['page_001.png', 'page_002.png'])
            self.assertEqual(sorted(path.name for path in output_dir.iterdir()), ['page_001.png', 'page_002.png'])
            with Image.open(result[0]) as first, Image.open(result[1]) as second:
                self.assertEqual(first.size, (144, 288))
                self.assertEqual(second.size, (288, 144))

    def test_gui_mode_exposes_render_errors(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with self.assertRaises(Exception):
                convert.pdf_to_images(str(Path(temp_dir) / 'missing.pdf'), temp_dir, raise_errors=True)

    def test_cli_mode_returns_failure_without_raising(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch('builtins.print'):
                self.assertEqual(convert.pdf_to_images(str(Path(temp_dir) / 'missing.pdf'), temp_dir), [])


if __name__ == '__main__':
    unittest.main()