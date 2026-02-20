from markdown_to_block import markdown_to_blocks, block_to_block_type, BlockType
from htmlnode import HTMLNode, ParentNode, LeafNode, text_node_to_html_node
from text_to_textnodes import text_to_textnodes



def markdown_to_html_node(markdown):
    block_dict = {BlockType.HEADING:"h1", BlockType.PARAGRAPH: "p"}
    split = markdown_to_blocks(markdown)
    child = []
    for block in split:
        b_type = block_to_block_type(block)
        #print(block, b_type, "\n")
        parent = ParentNode(b_type, [text_node_to_html_node(i) for i in text_to_textnodes(block)],)
        print(parent)
        







#TEST ZONE ↓↓↓↓↓↓↓

short_test = """
# This is a heading

This is a paragraph of text. It has some **bold** and _italic_ words inside of it.

"""


string_test = """
# This is a heading

This is a paragraph of text. It has some **bold** and _italic_ words inside of it.

- This is the first list item in a list block
- This is a list item
- This is another list item

1. This is a ordered List
2. And so is this!

'> This is a Quote text
``` This is a Code text```
"""

print(markdown_to_html_node(short_test))