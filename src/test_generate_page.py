from generate_page import extract_title
import unittest

class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        md = """
# This is a header.

This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        tested_md1 = extract_title(md) 
        self.assertEqual(tested_md1,"This is a header.")

        md2 = """

# This is a header.

This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""

        tested_md2 = extract_title(md2) 
        self.assertEqual(tested_md2, "This is a header.")


        md3 = """
There is no header.

This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
 
        with self.assertRaises(Exception):
            extract_title(md3)
