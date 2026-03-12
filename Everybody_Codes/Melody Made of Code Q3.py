from Everybody_Codes.Node import Node
file = open("../input").read().split("\n")

for line in file[0:1]:
    idt, plug, left_socket, right_socket, data = line.split(",")
    idt, plug, left_socket, right_socket = idt[idt.find('=')+1:], plug[plug.find('=')+1:].split(" "), left_socket[left_socket.find('=')+1:].split(" "), right_socket[right_socket.find('=')+1:].split(" ")
    root = Node(idt,plug,left_socket,right_socket,data)


def add_node(node, node_to_add):
    if node is None:
        return 0
    print(node.id, node_to_add.id, node_to_add.plug[1], node.left_socket, node_to_add.plug[1] in node.left_socket )
    if node.left is None and (node_to_add.plug[0] in node.left_socket or node_to_add.plug[1] in node.left_socket):
        node.left = node_to_add
        return 1

    elif add_node(node.left, node_to_add) == 1:
        return 1

    elif node.right is None and (node_to_add.plug[0] in node.right_socket or node_to_add.plug[1] in node.right_socket):
        node.right = node_to_add
        return 1

    elif add_node(node.right, node_to_add) == 1:
        return 1

    return 0

for line in file[1:]:
    idt, plug, left_socket, right_socket, data = line.split(",")
    idt, plug, left_socket, right_socket = idt[idt.find('=')+1:], plug[plug.find('=')+1:].split(" "), left_socket[left_socket.find('=')+1:].split(" "), right_socket[right_socket.find('=')+1:].split(" ")
    node_to_add = Node(idt,plug,left_socket,right_socket,data)
    add_node(root, node_to_add)

root.traverse_tree(root)
total = 0
node_list = list(map(int, root.get_read_ids()))
for index, node_val in enumerate(node_list):
    total += node_val * (index+1)

print(total)





