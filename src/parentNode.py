from htmlNode import HTMLNode

class ParentNode(HTMLNode):
    '''Type of HTMLNode that can store multiple HTML Tags. Requires children.'''
    '''Hanldes nesting HTMLNodes. Anynode that is not a LeafNode is a ParentNode.'''

    def __init__(self, tag: str, children: list[object], props: dict | None = None) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError('ERROR: ParentNode was not given a tag')
        if self.children is None:
            raise ValueError('ERROR: ParentNode was not given any children')

        msg = f'<{self.tag}{self.props_to_html()}>'
        msg_end = f'</{self.tag}>'
        for child in self.children:
            msg = msg + child.to_html()
        msg = msg + msg_end
        return msg
