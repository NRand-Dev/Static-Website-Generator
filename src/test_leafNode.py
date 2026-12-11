import unittest

from leafNode import LeafNode

class TestLeafNode(unittest.TestCase):

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(
            node.to_html(),
            '<p>Hello, world!</p>')

    def test_leaf_to_html_b(self):
        node = LeafNode('b', 'TestLeaf')
        self.assertEqual(
            node.to_html(),
            '<b>TestLeaf</b>')

    def test_html_heading(self):
        node = LeafNode('h1', 'TestLeaf')
        self.assertEqual(
            node.to_html(),
            '<h1>TestLeaf</h1>')

    def test_leaf_to_html_a(self):
        node = LeafNode('a', 'Click me!', {'href': 'https://www.TestLeaf.com'})
        self.assertEqual(
            node.to_html(),
            '<a href=https://www.TestLeaf.com>Click me!</a>')

    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, 'Hello, world!')
        self.assertEqual(
            node.to_html(),
            'Hello, world!')

if __name__ == '__main__':
    unittest.main()
