from collections import defaultdict
from collections import deque
file = open("/Users/andyfang/Advent-1/large_input.txt").read().split("\n")

connections = defaultdict(set)

for line in file:
    line = line.strip()
    if not line:
        continue
    
    x, rest = line.split("-")
    for neighbor in rest.split(","):
        connections[x].add(neighbor)
        connections[neighbor].add(x)


corners = []
for k in connections:
    if len(connections[k]) == 2:
        corners.append(k)
print(corners)

def length_bfs():
    dq = deque()
    dq.append((corners[0], 0))
    visited = set()
    while dq:
        node, length = dq.popleft()
        print(node, length, connections[node])
        visited.add(node)
        if node != corners[0] and node in corners:
            return length
        for light in connections[node]:
            if len(connections[light]) >= 4:
                continue
            if light in visited:
                continue
            dq.append((light, length + 1))

def middle_light_bfs(start):
    dist = {start:0}
    dq = deque([start])
    while dq:
        curr = dq.popleft()
        for neighbor in connections[curr]:
            if neighbor not in dist:
                dist[neighbor] = dist[curr] + 1
                dq.append(neighbor)
    return dist

dist1 = middle_light_bfs('67')
dist2 = middle_light_bfs('688')
middle_node = [node for node in connections if dist1[node] == 40 and dist2[node] == 40]
print(middle_node)




