from Everybody_Codes.Node import Node
file = open("../input").read().split("\n")

for line in file[0:1]:
    idt, plug, left_socket, right_socket, data = line.split(",")
    idt, plug, left_socket, right_socket = idt[idt.find('=')+1:], plug[plug.find('=')+1:], left_socket[left_socket.find('=')+1:], right_socket[right_socket.find('=')+1:]
    root = Node(idt,plug,left_socket,right_socket,data)


def add_node(node, node_to_add):
    if node is None:
        return 0
    
    if node.left is None and node.left_socket == node_to_add.plug:
        node.left = node_to_add
        return 1

    elif add_node(node.left, node_to_add) == 1:
        return 1

    elif node.right is None and node.right_socket == node_to_add.plug:
        node.right = node_to_add
        return 1

    elif add_node(node.right, node_to_add) == 1:
        return 1

    return 0

for line in file[1:]:
    idt, plug, left_socket, right_socket, data = line.split(",")
    idt, plug, left_socket, right_socket = idt[idt.find('=')+1:], plug[plug.find('=')+1:], left_socket[left_socket.find('=')+1:], right_socket[right_socket.find('=')+1:]
    node_to_add = Node(idt,plug,left_socket,right_socket,data)
    add_node(root, node_to_add)

print(root.left.id)
root.traverse_tree(root)
total = 0
node_list = list(map(int, root.get_read_ids()))
for index, node_val in enumerate(node_list):
    total += node_val * (index+1)

print(total)





