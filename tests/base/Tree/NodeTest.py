from unittest import TestCase
from crafter.base.Tree.Node import Node

class NodeTest(TestCase):
    def setUp(self):
        self.node = Node()

    def test_add_child(self):
        child = Node()
        self.node.add_child("child", child)
        self.assertIn("child", self.node.get_children())
        self.assertEqual(self.node.get_children()["child"], child)

    def test_is_leaf(self):
        self.assertTrue(self.node.is_leaf())
        child = Node()
        self.node.add_child("child", child)
        self.assertFalse(self.node.is_leaf())

    def test_is_root(self):
        self.assertTrue(self.node.is_root())
        child = Node()
        self.node.add_child("child", child)
        self.assertFalse(child.is_root())

    def test_call(self):
        class TestNode(Node):
            def __init__(self):
                super().__init__()
                self.called = False

            def test_method(self):
                self.called = True

        root = TestNode()
        child1 = TestNode()
        child2 = TestNode()
        root.add_child("child1", child1)
        root.add_child("child2", child2)
        root.call("test_method")
        self.assertTrue(root.called)
        self.assertTrue(child1.called)
        self.assertTrue(child2.called)
