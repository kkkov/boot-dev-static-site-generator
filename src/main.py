from textnode import TextNode, TextType
from copy_files import prep_dest, copy_files
from generate_page import generate_pages_recursive
import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    src_path = "static"
    dest_path = "public"

    prep_dest(dest_path)
    copy_files(src_path, dest_path)
    generate_pages_recursive("content", "template.html", "public", basepath)

main()
