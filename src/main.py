from textnode import TextNode, TextType
from copy_files import prep_dest, copy_files
from generate_page import generate_pages_recursive
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def main():
    src_path = "static"
    dest_path = "public"
    from_path = 'content'

    prep_dest(dest_path)
    copy_files(src_path, dest_path)
    generate_pages_recursive(from_path, "template.html", "public")

main()
