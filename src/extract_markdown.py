from htmlnode import HTMLNode, ParentNode, LeafNode
from textnode import TextNode, TextType
import re

def extract_markdown_images(text):
    matches = re.findall(r"!\[(.*?)\]" r"\((.*?)\)", text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"\[(.*?)\]" r"\((.*?)\)", text)
    return matches


#TEST ZONE ↓↓↓↓↓↓↓

#print(extract_markdown_links("This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev), also [x](x.com)"))
#print(extract_markdown_images("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)"))