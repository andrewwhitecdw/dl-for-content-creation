import os
import unittest

HTML_PATH = os.path.join(os.path.dirname(__file__), '..', 'index.html')


class TestBrTag(unittest.TestCase):
    def test_no_invalid_closing_br(self):
        with open(HTML_PATH, 'r', encoding='utf-8') as f:
            html = f.read()
        self.assertNotIn(
            '</br>',
            html,
            '</br> is not valid HTML; use <br> instead'
        )


