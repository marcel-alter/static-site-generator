from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextNode, TextType




def split_nodes_delimiter(old_nodes, delimiter, text_type):
    #types = {"**": TextType.BOLD, "_": TextType.ITALIC, "`": TextType.CODE}
    final_nodes = []
    for node in old_nodes:
        new_nodes = []
        temp_node = []
        deli_node = []
        count = 0
        index = -1
        if node.text_type != TextType.TEXT:
            final_nodes.append(node)
            continue
        if delimiter not in node.text:
            final_nodes.append(node)
            continue
        else:
            while index < len(node.text) -1:
                index += 1
                char = node.text[index]
                if char == delimiter or node.text[index:index+len(delimiter)] == delimiter:
                    count += 1
                    index += len(delimiter) - 1
                    if len(temp_node) > 0:
                        new_nodes.append(TextNode("".join(temp_node), TextType.TEXT))
                        temp_node = []
                    if count == 2:
                        if len(deli_node) > 0:
                            new_nodes.append(TextNode("".join(deli_node), text_type))
                            deli_node = []
                        count = 0
                    continue
                if count == 0:
                    temp_node.append(char)
                if count == 1:
                    deli_node.append(char)
            if len(temp_node) != 0:
                new_nodes.append(TextNode("".join(temp_node), TextType.TEXT))
            temp_node = []
            if len(deli_node) != 0:
                new_nodes.append(TextNode("".join(deli_node), text_type))
        if new_nodes and count == 1:
            raise Exception("only one delimeter found!")
        final_nodes.extend(new_nodes)
    return final_nodes


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        split_nodes = []
        sections = old_node.text.split(delimiter)
        if len(sections) % 2 == 0:
            raise ValueError("invalid markdown, formatted section not closed")
        for i in range(len(sections)):
            if sections[i] == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(sections[i], TextType.TEXT))
            else:
                split_nodes.append(TextNode(sections[i], text_type))
        new_nodes.extend(split_nodes)
    return new_nodes




link_list = [
             TextNode("This is a paragraph with a (https://www.google.com).[link]", TextType.TEXT),
             TextNode("This is a [link]paragraph with a [link](https://www.google.com).", TextType.TEXT),
             TextNode("This is a paragraph with a [link](https://www.google.com).", TextType.TEXT),


]
node3 = TextNode("This is a paragraph with a [link](https://www.google.com).", TextType.TEXT)
node2 = TextNode("This is text with a **bolded phrase** in the middle", TextType.TEXT)
node = TextNode("This is text with a `code block` word", TextType.TEXT)
#print(split_nodes_delimiter(link_list, "[link]", TextType.LINK))
#print(split_nodes_delimiter([node2], "**", TextType.BOLD))
node = TextNode("**bold** and _italic_", TextType.TEXT)
test = split_nodes_delimiter([node], "**", TextType.BOLD)
test2 = split_nodes_delimiter(test, "_", TextType.ITALIC)
#print(test2)
