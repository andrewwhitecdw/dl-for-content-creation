import os
import re
import unittest

HTML_PATH = os.path.join(os.path.dirname(__file__), '..', 'index.html')


class TestAnchors(unittest.TestCase):
    def test_all_anchor_tags_are_closed(self):
        with open(HTML_PATH, 'r', encoding='utf-8') as f:
            html = f.read()
        self.assertEqual(
            len(re.findall(r'<a\b', html)),
            len(re.findall(r'</a>', html)),
            'Every <a> opening tag must have a matching </a>'
        )


if __name__ == '__main__':
    unittest.main()
