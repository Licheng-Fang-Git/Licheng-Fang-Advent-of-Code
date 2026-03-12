file = open("../input").read().split("\n")

connections = {}
for line in file:
    component, components = line.split(": ")
    components = components.split(" ")
    components.append(component)
    print(component, components)
    for c in components:
        if c in connections:
            connections[c].append(c)
        