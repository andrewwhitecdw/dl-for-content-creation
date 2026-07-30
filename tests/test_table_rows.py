import os
import unittest

HTML_PATH = os.path.join(os.path.dirname(__file__), '..', 'index.html')


class TestTableRows(unittest.TestCase):
    def setUp(self):
        with open(HTML_PATH, 'r', encoding='utf-8') as f:
            self.html = f.read()

    def test_table_rows_are_balanced(self):
        self.assertEqual(
            self.html.count('<tr>'),
            self.html.count('</tr>'),
            'Every <tr> must have a matching </tr>'
        )


if __name__ == '__main__':
    unittest.main()
