from htmlNode import HTMLNode

class LeafNode(HTMLNode):
    '''Type of HTMLNode that represents a single tag with no children'''

    def __init__(self, tag, value: str, props: dict | None = None):
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        # Render HTML String
        if self.value is None:
            raise ValueError('ERROR: LeafNode was not given a value')
        if self.tag is None:
            return self.value
        return f'<{self.tag}{super().props_to_html()}>{self.value}</{self.tag}>'

    def __repr__(self) -> str:
        return f'LeafNode({self.tag}, {self.value}, {self.props})'
