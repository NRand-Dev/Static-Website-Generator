import unittest

from htmlNode import HTMLNode
from leafNode import LeafNode
from parentNode import ParentNode

class TestParentNode(unittest.TestCase):

    def test_to_html_with_children(self):
        child_node = LeafNode('span', 'child')
        parent_node = ParentNode('div', [child_node])
        self.assertEqual(
            parent_node.to_html(),
            '<div><span>child</span></div>')

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>")

    def test_parent_in_parent(self):
        nested_parent = ParentNode('nested_parent', [])
        parent = ParentNode('P1', [nested_parent])
        self.assertEqual(
            parent.to_html(),
            '<P1><nested_parent></nested_parent></P1>'
        )

    def test_to_html_with_no_children(self):
        parent = ParentNode('h1', [], {'prop1': 'URL'})
        self.assertEqual(
            parent.to_html(),
            '<h1 prop1=URL></h1>'
        )

    def test_parent_with_no_tag(self):
        child = LeafNode('b', 'Child Data')
        parent = ParentNode('', [child])
        self.assertEqual(
            parent.to_html(),
            '<><b>Child Data</b></>')
