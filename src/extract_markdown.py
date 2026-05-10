from htmlnode import HTMLNode, ParentNode, LeafNode
from textnode import TextNode, TextType
import re

def extract_markdown_images(text):
    matches = re.findall(r"!\[(.*?)\]" r"\((.*?)\)", text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"\[(.*?)\]" r"\((.*?)\)", text)
    return matches

def extract_title(markdown):
    title_line = markdown.split("\n")[0]
    if title_line[0] != "#":
        raise Exception("ERROR: Title must begin with #")
    count = 0
    for ch in title_line:
        if ch == "#":
            count += 1
        else:
            return title_line[count:].strip()


#TEST ZONE ↓↓↓↓↓↓↓

#print(extract_markdown_links("This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev), also [x](x.com)"))
#print(extract_markdown_images("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)"))