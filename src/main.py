from textnode import TextNode, TextType
from copy_static import copy_static
from generate_page import generate_pages_recursive
import sys



def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    print(sys.argv, basepath)
    copy_static("static", "docs/")
    generate_pages_recursive("content/", "template.html", "docs/", basepath)



if __name__ == "__main__":
    
    print("Starting Static Site Generator!")
    main()