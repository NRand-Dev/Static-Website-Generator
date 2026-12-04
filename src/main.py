"""Shebang ensures the correct python interpreter is used."""
# Use usr/bin/env as opposed to usr/bin/python as env allows a specified interpreter to be run instead of the default.
#!/usr/bin/env python3

"""Static Site Generator - Convert Markdown files & Images to HTML."""

from htmlnode import HTMLNode
from textnode import TextNode, TextType


def main():
    """Entry point for the script."""
    # Application logic goes here
    print('Hello World!')

    #node = TextNode('Howdy ho neghbor', TextType.LINK, "www.nathanr.com")
    #print(node)

    ### HTML NODE TEST
    html = HTMLNode('Hello there', 'Value', None, props={
        "href": "https://www.google.com",
        "target": "_blank",
    } )
    print(html.__repr__())


if __name__ == '__main__':
    main()
