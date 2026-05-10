from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextNode, TextType
from extract_markdown import extract_markdown_images, extract_markdown_links

def split_nodes_link(old_nodes):
    extract = extract_markdown_links(old_nodes)
    #print(extract[0][0]+extract[0][1])
    split = old_nodes.split(f"[{extract[0][0]}]({extract[0][1]})")
    return split

def split_nodes_link(old_nodes):
    final_nodes = []
    for node in old_nodes:
        extract = extract_markdown_links(node.text)
        e_count = 0
        new_nodes = []
        temp_node = []
        index = -1
        #print(f"[{extract[e_count][0]}]({extract[e_count][1]})"           ,"!!!!!")
        if not extract:
            final_nodes.append(node)
            continue
        else:
            while index < len(node.text) -1:
                index += 1
                char = node.text[index]
                if len(extract) > e_count:
                    delimiter = f"[{extract[e_count][0]}]({extract[e_count][1]})"
                if node.text[index:index+len(delimiter)] == delimiter:
                    index += len(delimiter) - 1
                    if len(temp_node) > 0:
                        new_nodes.append(TextNode("".join(temp_node), TextType.TEXT))
                        temp_node = []
                    new_nodes.append(TextNode(extract[e_count][0], TextType.LINK, extract[e_count][1]))
                    e_count += 1
                    continue
                temp_node.append(char)
            if len(temp_node) != 0:
                new_nodes.append(TextNode("".join(temp_node), TextType.TEXT))
            temp_node = []
        final_nodes.extend(new_nodes)
    return final_nodes

def split_nodes_image(old_nodes):
    final_nodes = []
    for node in old_nodes:
        extract = extract_markdown_images(node.text)
        e_count = 0
        new_nodes = []
        temp_node = []
        index = -1
        #print(f"[{extract[e_count][0]}]({extract[e_count][1]})"           ,"!!!!!")
        if not extract:
            final_nodes.append(node)
            continue
        else:
            while index < len(node.text) -1:
                index += 1
                char = node.text[index]
                delimiter = f"![{extract[e_count][0]}]({extract[e_count][1]})"
                if node.text[index:index+len(delimiter)] == delimiter:
                    index += len(delimiter) - 1
                    if len(temp_node) > 0:
                        new_nodes.append(TextNode("".join(temp_node), TextType.TEXT))
                        temp_node = []
                    new_nodes.append(TextNode(extract[e_count][0], TextType.IMAGE, extract[e_count][1]))
                    if len(extract) -1 > e_count:
                        e_count += 1
                    continue
                temp_node.append(char)
            if len(temp_node) != 0:
                new_nodes.append(TextNode("".join(temp_node), TextType.TEXT))
            temp_node = []
        final_nodes.extend(new_nodes)
    return final_nodes

def split_nodes_image(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        images = extract_markdown_images(original_text)
        if len(images) == 0:
            new_nodes.append(old_node)
            continue
        for image in images:
            sections = original_text.split(f"![{image[0]}]({image[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(
                TextNode(
                    image[0],
                    TextType.IMAGE,
                    image[1],
                )
            )
            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes


def split_nodes_link(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        links = extract_markdown_links(original_text)
        if len(links) == 0:
            new_nodes.append(old_node)
            continue
        for link in links:
            sections = original_text.split(f"[{link[0]}]({link[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, link section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))
            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes


#TEST ZONE ↓↓↓↓↓↓

#node = TextNode("This is text with a [link](https://boot.dev) and [another link](https://blog.boot.dev) with text that follows",TextType.TEXT,)
#node2 = TextNode("This is text with a link [to google](https://www.google.com) and [to twitter](https://www.twitter.com) and some",TextType.TEXT,)
#imagen = TextNode("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png) and some",TextType.TEXT,)
#result = [item for t in node for item in t]
#print(result)

#print(split_nodes_link([node2]))