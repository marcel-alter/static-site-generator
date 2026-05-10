import os, shutil, re
from block_to_html import markdown_to_html_node
from htmlnode import HTMLNode, LeafNode, ParentNode
from extract_markdown import extract_title

def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    if not os.path.exists(from_path):
        raise Exception("from_path does not exist!")
    if not os.path.exists(template_path):
        raise Exception("template_path does not exist!")
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)    

    with open(from_path,"r", encoding="utf-8") as from_file, open(template_path, "r", encoding="utf-8") as template_file, open(dest_path, "w", encoding="utf-8") as dest_file:
        from_content = from_file.read()
        template_content = template_file.read()

        html_string = markdown_to_html_node(from_content).to_html()
        html_title = extract_title(from_content)

        new_content = re.sub(r"\{\{\s*Content\s*\}\}", html_string, template_content)
        new_content2 = re.sub(r"\{\{\s*Title\s*\}\}", html_title, new_content)
        dest_file.write(new_content2)
         
def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    if not os.path.exists(dir_path_content):
        raise Exception("from_path does not exist!")
    if not os.path.exists(template_path):
        raise Exception("template_path does not exist!")
    os.makedirs(dest_dir_path, exist_ok=True)   
    dir_content = os.listdir(dir_path_content)

    for content in dir_content:
        content_path = os.path.join(dir_path_content, content)
        dest_path = os.path.join(dest_dir_path, content)

        if content_path[-3:] == ".md":
            dest_path = os.path.join(dest_dir_path, content[:-3] + ".html")
            print(f"Generating page from {content_path} to {dest_path} using {template_path}")
            with open(content_path,"r", encoding="utf-8") as from_file, open(template_path, "r", encoding="utf-8") as template_file, open(dest_path, "w", encoding="utf-8") as dest_file:
                from_content = from_file.read()
                template_content = template_file.read()

                html_string = markdown_to_html_node(from_content).to_html()
                html_title = extract_title(from_content)

                new_content = re.sub(r"\{\{\s*Content\s*\}\}", html_string, template_content)
                new_content = re.sub(r"\{\{\s*Title\s*\}\}", html_title, new_content)
                new_content = new_content.replace('href="/', f'href="{basepath}')
                new_content = new_content.replace('src="/', f'src="{basepath}')
                dest_file.write(new_content)

        elif os.path.isdir(content_path):
            generate_pages_recursive(content_path, template_path, dest_path, basepath)
    
#TEST ZONE ▼▼▼▼▼▼▼▼▼↓↓↓↓↓↓↓↓↓↓

#from_pa = "/home/haku/workspace/github.com/marcel-alter/static-site-generator/content/index.md"
#templ = "/home/haku/workspace/github.com/marcel-alter/static-site-generator/template.html"
#dest_pa = "/home/haku/workspace/github.com/marcel-alter/static-site-generator/new_file.html"
#generate_page(from_pa, templ, dest_pa)
#print(generate_pages_recursive("/home/haku/workspace/github.com/marcel-alter/static-site-generator/content","test", "test"))
