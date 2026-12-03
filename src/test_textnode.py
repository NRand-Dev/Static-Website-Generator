import unittest
from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):

    def test_eq(self): # Verify equal values
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_false(self):
        node = TextNode('Test Node', TextType.TEXT)
        node2 = TextNode('Test Node 2', TextType.LINK)
        self.assertNotEqual(node, node2)

    def test_no_url(self):
        node = TextNode('Test Node', TextType.CODE)
        self.assertEqual(node.url, None)

    def test_text_type_eq(self):
        node = ('Test Node', TextType.BOLD)
        node2 = ('Test Node', TextType.BOLD)
        self.assertEqual(node, node2)

    def test_text_type_eq_false(self):
        node = ('Test Node', TextType.TEXT)
        node2 = ('Test Node', TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_repr(self): # Test representation of node
        node = TextNode('This is a text node', TextType.TEXT, 'https://boot.dev')
        print(repr(node))
        self.assertEqual('TextNode(This is a text node, text, https://boot.dev)', repr(node))


if __name__ == '__main__':
    unittest.main()
