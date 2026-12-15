from textnode import TextNode, TextType
from copy_files import prep_dest, copy_files
from generate_page import generate_page
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def main():
    src_path = "static"
    dest_path = "public"
    from_path = 'content/index.md'

    prep_dest(dest_path)
    copy_files(src_path, dest_path)
    generate_page(from_path, "template.html", "public/index.html")

main()
