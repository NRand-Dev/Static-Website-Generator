from enum import Enum


class TextType(Enum):
    TEXT = 'text'
    BOLD = 'bold'
    ITALIC = 'italic'
    CODE = 'code'
    LINK = 'link'
    IMAGE = 'image'


class TextNode:
    """Default Node for data before being converted to HTML Node."""

    def __init__(self, text: str, text_type: TextType, url: None | str = None) -> None:
        # Text - Content of Node
        self.text = text
        # Text_Type - The type of text in this node. Match to enum.
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: object, /) -> bool:
        if not isinstance(other, TextNode):
            return False
        return(
            self.text_type == other.text_type
            and self.text == other.text
            and self.url == other.url
        )

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
