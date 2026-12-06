"""
Binary search tree

A tree where each node's left subtree holds smaller values and its right subtree holds
values greater than or equal to it. tree() returns the whole tree as nested dictionaries.

Time:  insert O(log n) average, O(n) worst (values arriving in sorted order make a chain)
Space: O(n)  one node per value
"""

class Node:

    def __init__(self, value):
        self.value = value
        self.left_node = None
        self.right_node = None


    def add_node(self, value):

        if value >= self.value:
            if self.right_node is None:
                self.right_node = Node(value)

            else:
                self.right_node.add_node(value)

        else:
            if self.left_node is None:
                self.left_node = Node(value)

            else:
                self.left_node.add_node(value)

    def tree(self):
        tree_dict = {
            'Root Node': self.value,
            'Right Node': self.right_node.tree() if self.right_node else None,
            'Left Node': self.left_node.tree() if self.left_node else None
        }
        return tree_dict

tree_1 = Node(5)
tree_1.add_node(6)
tree_1.add_node(4)
tree_1.add_node(10)
tree_1.add_node(100)
print(tree_1.tree())
