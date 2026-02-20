#from htmlnode import ParentNode, HTMLNode, LeafNode, text_node_to_html_node
from split_nodes_delimeter import split_nodes_delimiter
from split_images_links import split_nodes_image, split_nodes_link
from textnode import TextNode, TextType

def text_to_textnodes(text):
    node1 = TextNode(text, TextType.TEXT)
    node2 = split_nodes_image([node1])
    node3 = split_nodes_link(node2)
    node4 = split_nodes_delimiter(node3,  "**", TextType.BOLD)
    node5 = split_nodes_delimiter(node4, "_", TextType.ITALIC)
    node6 = split_nodes_delimiter(node5, "`", TextType.CODE)
    return node6






#TEST ZONE ↓↓↓↓↓↓↓
#test = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
#print(text_to_textnodes(test))