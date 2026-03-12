block1, block2 = open("../input").read().split("\n\n")
device = {}
for inpt in block1.split("\n"):
    input_wire, output_wire = inpt.split(": ")
    device[input_wire] = int(output_wire)

print(device)
z_gates = []
for line in block2.split('\n'):
    output_wire = line.split(" ")[-1]
    if "z" == output_wire[0]:
        z_gates.append(-1)

print(z_gates)

def solve_one():
    visited = set()
    while -1 in z_gates:
        for line in block2.split('\n'):
            input1, gate, input2, arrow, output_wire = line.split(" ")
            print(input1, gate, input2, arrow, output_wire)
            if (input1, gate, input2, output_wire) in visited:
                continue

            if input1 in device and input2 in device:
                if gate == "AND":
                    device[output_wire] = device[input1] & device[input2]
                elif gate == "OR":
                    device[output_wire] = device[input1] | device[input2]
                elif gate == "XOR":
                    device[output_wire] = device[input1] ^ device[input2]

                visited.add((input1, gate, input2, output_wire))
                if "z" == output_wire[0]:
                    z_gates[int(output_wire[1:])] = device[output_wire]
    reverse_z_gates = "".join(map(str,z_gates[::-1]))
    print(int(reverse_z_gates,2))

solve_one()
