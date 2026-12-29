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

def part_one():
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
                return (node, length)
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
    second_corner, length_squ = length_bfs()
    dist1 = middle_light_bfs(second_corner)
    dist2 = middle_light_bfs(second_corner)
    middle_node = [node for node in connections if dist1[node] == length_squ and dist2[node] == length_squ]
    return middle_node

def part_two():
    coordinate_id1 = (11,20)
    coordinate_id2 = (10,22)
    coordinate_id3 = (12,20)
    grid = []
    for conn in connections:
        




