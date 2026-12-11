

class HTMLNode():
    '''Receives data and converts to HTML'''

    def __init__(self, tag: str | None = None, value: str | None = None, children: list[object] | None = None, props: dict | None = None) -> None:
        self.tag = tag # HTML Tag
        self.value = value # Value but in between HTML tags
        self.children = children # Nested HTMLNode if relevant
        self.props = props # Extra data like urls, hrefs, etc. Extra meta-data that can be passed


    def to_html(self):
        # Child classes will override this to render HTML
        raise NotImplementedError

    def props_to_html(self) -> str:
        if self.props is None or self.props == 0:
            return ''
        string = ''
        for prop in self.props:
            string += f' {prop}={self.props[prop]}'
        return string

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props_to_html()})"
