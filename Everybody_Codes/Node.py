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
        self.connection = "weak"
        self.node_list = []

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

    def length_nodes(self):
        return len(self.read_list)

    def update_connection(self, strength):
        self.connection = strength

    def clockwise_list(self, node):
        if node is None:
            return
        self.clockwise_list(node.right)
        self.node_list.append(node)
        self.clockwise_list(node.left)
        return

    def get_clockwise_node(self, root, node):
        self.node_list = []
        self.clockwise_list(root)
        c =[n.id for n in self.node_list]
        print(c)
        self.read_list = []
        self.traverse_tree(root)
        print(self.read_list)
        for i in range(len(self.node_list)):
            if self.node_list[i].id == node.id:
                i = (i+1) % len(self.node_list)
                return self.node_list[i]
