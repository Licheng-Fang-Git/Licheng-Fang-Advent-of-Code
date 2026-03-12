class Node:
    def __init__(self, id, plug, left, right, data):
        self.id = id
        self.plug= plug
        self.left_socket = left
        self.right_socket = right
        self.data = data
        self.left = None
        self.right = None
        self.read_list = []

    def get_left(self):
        return self.left_socket

    def get_right(self):
        return self.right_socket

    def get_read_ids(self):
        return self.read_list

    def traverse_tree(self, node):
        if node is None:
            return
        self.traverse_tree(node.left)
        print(node.id)
        self.read_list.append(node.id)
        self.traverse_tree(node.right)
        return