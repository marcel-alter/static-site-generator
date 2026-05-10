from markdown_to_block import markdown_to_blocks, block_to_block_type, BlockType
from htmlnode import HTMLNode, ParentNode, LeafNode, text_node_to_html_node
from text_to_textnodes import text_to_textnodes
from textnode import TextNode, TextType
import re

def text_to_children(line):
    new_leafs = []
    text_nodes = text_to_textnodes(line)
    #print(text_nodes,"!!!!")
    for node in text_nodes:
        new_leafs.append(text_node_to_html_node(node))
    return new_leafs

def list_helper(block, b_type):
    new_parents = []
    if b_type == BlockType.ULIST:
        lines = block.strip("-").split("\n-")
        for line in lines:
            new_parents.append(ParentNode("li", text_to_children(line.strip())))
        return new_parents
    if b_type == BlockType.OLIST:
        lines = re.split(r"\n\d+\.", block.strip("1."))
        for line in lines:
            new_parents.append(ParentNode("li", text_to_children(line.strip())))
        return new_parents

def mark_helper(b_type, block):
    if b_type == BlockType.PARAGRAPH:
        p_split = block.split("\n")
        p_split = [i.strip() for i in p_split]
        p_join = " ".join(p_split)
        return ParentNode("p", [text_node_to_html_node(i) for i in text_to_textnodes(p_join)],)
    if b_type == BlockType.QUOTE:
        #return ParentNode("blockquote", [text_node_to_html_node(i) for i in text_to_textnodes(block.strip(">").strip())],)
        p_split = block.split("\n")
        p_split = [i.strip(">").strip() for i in p_split]
        p_join = " ".join(p_split)
        return ParentNode("blockquote", [text_node_to_html_node(i) for i in text_to_textnodes(p_join)],)
    if b_type == BlockType.CODE:
        #p_split = block.strip("```\n").split("\n")
        p_split = block[4:-3].split("\n")
        p_split = [i.strip() for i in p_split]
        p_join = "\n".join(p_split)
        return ParentNode("pre", [ParentNode("code", [LeafNode(None, p_join)])],)
    if b_type == BlockType.HEADING:
        count = 0
        go = True
        while go:
            if block[count] == "#":
                count += 1
            else: go = False
        return ParentNode(f"h{count}", [text_node_to_html_node(i) for i in text_to_textnodes(block[count:].strip())],)
    if b_type == BlockType.ULIST:
        parents = list_helper(block, b_type)
        return ParentNode("ul", parents,)
    if b_type == BlockType.OLIST:
        parents = list_helper(block, b_type)
        return ParentNode("ol", parents,)


def markdown_to_html_node(markdown):
    #block_dict = {BlockType.HEADING:"h1", BlockType.PARAGRAPH: "p", BlockType.ULIST: "ul", BlockType.QUOTE:"blockquote", BlockType.CODE:"code", BlockType.OLIST:"ol"}
    split = markdown_to_blocks(markdown)
    grandparent = ParentNode("div",[])
    for block in split:
        b_type = block_to_block_type(block)
        parent = mark_helper(b_type, block)
        grandparent.children.append(parent)
    return grandparent
        



#TEST ZONE ↓↓↓↓↓↓↓

md = """
    This is **bolded** paragraph
    text in a p
    tag here

    This is another paragraph with _italic_ text and `code` here

    """
code_test = """
    ```
    This is text that _should_ remain
    the **same** even with inline stuff
    ```
    """

string_test = """
# This is a heading

This is a paragraph of text. It has some **bold** and _italic_ words inside of it.

- This is the first list item in a list block
- This is also a list item
- This is another list item
- A list item with **bold text** and an ![image](url)

1. This is a ordered List
2. And so is this!

> This is a Quote text
``` This is a Code text```
"""
list = """
- This is the first list item in a list block
- This is also list item
- This is another list item
- A list item with **bold text** and an ![image](url)

1. This is a ordered List
2. And so is this!

"""
single = "- A list item with **bold text** and an ![image](url)"

#print(markdown_to_html_node(code_test).to_html())

