import unittest

from htmlNode import HTMLNode

class TestHTMLNode(unittest.TestCase):

    def test_to_html_props(self):
        node = HTMLNode("div", "Hello, world!", None, {"class": "greeting", "href": "nrand.dev"})
        self.assertEqual(
            node.props_to_html(),
            ' class=greeting href=nrand.dev' )

    def test_node_with_no_props(self):
        # Should return empty string
        node = HTMLNode('Tag', 'Value', None, props={})
        self.assertEqual(
            node.props_to_html(),
            '')

    def test_node_with_no_tag(self):
        node = HTMLNode(None, 'Value', None, props=None)
        self.assertEqual(node.tag, None)

    def test_node_with_no_value(self):
        node = HTMLNode('Tag', None, None, props={})
        self.assertEqual(node.value, None)

    def test_repr(self):
        node = HTMLNode('Tag', 'Value', None, {'class': 'Barbarian'})
        ## Extra space is needed before properties print because props_to_html() adds a space to the beginning of each property.
        self.assertEqual(
            node.__repr__(),
            'HTMLNode(Tag, Value, None,  class=Barbarian)')


if __name__ == '__main__':
    unittest.main()
