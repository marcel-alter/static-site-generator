from htmlnode import ParentNode, LeafNode, HTMLNode
from textnode import TextType, TextNode
from enum import Enum




def markdown_to_blocks(markdown):
    blocks = []
    split = markdown.split("\n\n")
    for line in split:
        strip = line.strip()
        if strip:
            blocks.append(strip)
    return blocks



class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered_list"
    OLIST = "ordered_list"


def block_to_block_type(block):
    if block[0] == "#":
        return BlockType.HEADING
    if block[0].isnumeric():
        return BlockType.OLIST
    if block[0:3] == "```" and block[len(block)-3:len(block)] == "```":
        return BlockType.CODE
    if block[0] == "-":
        return BlockType.ULIST
    if block[0] == ">":
        return BlockType.QUOTE
    else:
        return BlockType.PARAGRAPH


#TEST ZONE ↓↓↓↓↓↓↓


string_test = """
# This is a heading

This is a paragraph of text. It has some **bold** and _italic_ words inside of it."

- This is the first list item in a list block
- This is a list item
- This is another list item
"""

test_blocks = ['# This is a heading', 'This is a paragraph of text.',
'It has some **bold** and _italic_ words inside of it."', 
'- This is the first list item in a list block\n- This is a list item\n- This is another list item',
'1. This is a ordered List',
'> This is a Quote text',
'``` This is a Code text```']

#for i in test_blocks:
#print(block_to_block_type(test_blocks[6]))