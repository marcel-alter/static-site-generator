from textnode import TextNode, TextType

class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    
    def to_html(self):
        raise NotImplementedError("should override from child")
    
    def props_to_html(self):
        space = " "
        total = ""
        if self.props:
            for prop in self.props:
                value = self.props[prop]
                total += f' {prop}="{value}"'
        return total
    
    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=""):
        super().__init__(tag=tag, value=value, children=None, props=props)

    def __repr__(self):
        return f"LeafNode Tag: {self.tag}, Value: {self.value}, Props: {self.props}"


    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNodes must have a value!")
        if self.tag:
            return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

        else:
            return self.value
        


class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=""):
        super().__init__(tag=tag, value=None, children=children, props=props)

    def __repr__(self):
        return f"ParentNode Tag: {self.tag},{len(self.children)} Children: {self.children}, Props: {self.props}"

    def to_html(self):
        if not self.tag:
            raise ValueError("ParentNode must have a tag!")
        #if not isinstance(self.children, HTMLNode):
        if len(self.children) == 0:
            raise ValueError("ParentNode must have children!")
        all_children = f"<{self.tag}>"

        for child in self.children:
            all_children += f"{child.to_html()}"

        all_children += f"{self.props_to_html()}</{self.tag}>"

        return all_children


# TextNode Converter !

def text_node_to_html_node(text_node):
    match text_node.text_type:
        case TextType.TEXT:
            return LeafNode(tag=None, value=text_node.text)
        case TextType.BOLD:
            return LeafNode(tag="b", value=text_node.text)
        case TextType.ITALIC:
            return LeafNode(tag="i", value=text_node.text)
        case TextType.CODE:
            return LeafNode(tag="code", value=text_node.text)
        case TextType.LINK:
            return LeafNode(tag="a", value=text_node.text, props={"href":text_node.url})
        case TextType.IMAGE:
            return LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
        case _:
            raise Exception("no valid TextType!", text_node.text_type)

# TEST AREA ↓↓↓↓

node = ParentNode(
    "p",[
        LeafNode("b", "Bold text"),
        LeafNode(None, "Normal text"),
        LeafNode("i", "italic text"),
        LeafNode(None, "Normal text"),
        ParentNode("link", [LeafNode("i", "italic text")])
        ],)

test_prop = {"href": "www.youtube.com"}
test_node = HTMLNode(tag="test_node",value="dreams", children="not_yet", props=test_prop)
test_leaf = LeafNode("b","bold!", test_prop)
test_parent = ParentNode("p",[test_leaf,node], props={"parent": "prop"})
test_textnode = TextNode("This is a text node", TextType.LINK, "www.youtube.com")
#print("TESTING: text to html")
#print(text_node_to_html_node(test_textnode).to_html())
#print(node.to_html())
