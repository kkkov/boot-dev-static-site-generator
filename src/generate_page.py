from block_markdown import markdown_to_html_node
import os

def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line.removeprefix("# ")
    raise Exception("no header found")

def generate_page(from_path, template_path, dest_path, basepath=None):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        md_file = f.read()
    with open(template_path) as f:    
        template_file = f.read()
    md_to_html_node = markdown_to_html_node(md_file)
    html = md_to_html_node.to_html()
    title = extract_title(md_file)
    template_file = template_file.replace("{{ Title }}", title)
    template_file = template_file.replace("{{ Content }}", html)
    template_file = template_file.replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, mode="w") as f:
        f.write(template_file)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath=None):
    content_list = os.listdir(dir_path_content)
    for i in content_list:
        if os.path.isfile(os.path.join(dir_path_content, i)) and i.endswith(".md"):
            generate_page(os.path.join(dir_path_content, i), template_path, os.path.join(dest_dir_path,i).replace(".md", ".html"), basepath)
        else:
            generate_pages_recursive(os.path.join(dir_path_content, i), template_path, os.path.join(dest_dir_path, i).replace(".md", ".html"))
            
