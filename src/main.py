from textnode import TextNode, TextType
#import textnode

print("Hello World")

def main():
    test = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")
    print(test) 


main()