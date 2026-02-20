import unittest

from htmlnode import HTMLNode


class TestTextNode(unittest.TestCase):

    def test_1(self):
        node = HTMLNode(tag="test_node",value="dreams", children="not_yet", props={"test": "ok_then", "test_02": "fine!_!"})
        node2 = HTMLNode(tag="test_node",value="dreams", props={"test": "ok_then", "test_02": "fine!_!"})
        self.assertNotEqual(node, node2)

    def test_2(self):
        node = HTMLNode(tag="test_node",value="dreams", children="not_yet", props={"test": "ok_then", "test_02": "fine!_!"})
        node2 = HTMLNode(tag="test_node",value="dreams", children="not_yet", props={"testsdfs": "ok_then", "test_02": "fine!_!"})
        self.assertNotEqual(node, node2)

    def test_3(self):
        node = HTMLNode(tag="test_node",value="dreams", children="not_yet", props={"test": "ok_then", "test_02": "fine!_!"})
        node2 = HTMLNode(tag="test_node",value="dreams", children="not_yety", props={"test": "ok_then", "test_02": "fine!_!"})
        self.assertNotEqual(node, node2)

    def test_4(self):
        node = HTMLNode(tag="test_node",value="dreams", children="not_yet", props={"test": "ok_then", "test_02": "fine!_!"})
        node2 = HTMLNode(tag="test_node",value="thoughts", children="not_yet", props={"test": "ok_then", "test_02": "fine!_!"})
        self.assertNotEqual(node, node2)

    def test_5(self):
        node = HTMLNode(tag="test_node",value="dreams", children="not_yet", props={"test": "ok_then", "test_02": "fine!_!"})
        node2 = HTMLNode(tag="noty",value="dreams", children="not_yet", props={"test": "ok_then", "test_02": "fine!_!"})
        self.assertNotEqual(node, node2)

    def test_6(self):
        node = HTMLNode(tag="test_node",value="dreams", children="not_yet", props={"test": "ok_then", "test_02": "fine!_!"})
        node2 = HTMLNode(value="dreams", children="not_yet", props={"test": "ok_then", "test_02": "fine!_!"})
        self.assertNotEqual(node, node2)

    def test_7(self):
        node = HTMLNode(tag="test_node",value="dreams", children="not_yet", props={"test": "ok_then", "test_02": "fine!_!"})
        node2 = HTMLNode(tag="test_node", children="not_yet")
        self.assertNotEqual(node, node2)

if __name__ == "__main__":
    unittest.main()