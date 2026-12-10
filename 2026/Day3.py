file = open("/Users/andyfang/Advent-1/input").read().split("\n")

visited_tree =  set()
forest = []
for line in file:
    forest.append(list(line))

# x = i and y = j
def find_diagonal_tree(x, y, forest_map):
    distance = 1
    x += 1
    y += 1
    total_squares = 0
    while x < len(forest_map) and y < len(forest_map[0]):
        if forest_map[x][y] == '.':
            x += 1
            y += 1
            distance += 1
            continue
        elif forest_map[x][y] == "#":
            print(x,y,distance)
            if forest_map[x-distance][y] == "#" and forest_map[x][y-distance] == "#":
                total_squares += 1
            x += 1
            y += 1
            distance += 1
    return total_squares

def rotate_square(x1,y1,x2,y2):
    dx, dy = x2 - x1, y2 - y1
    next_point = (x1 + dx, y1 + dy)
    next_point_after = (next_point[0] + dx, next_point[1] + dy)
    if forest[next_point[0]][next_point[1]] == "#" and forest[next_point_after[0]][next_point_after[1]]:
        return True



def part_one():
    total_squares = 0
    for i in range(len(forest)):
        for j in range(len(forest[0])):
            if forest[i][j] == ".":
                continue
            elif forest[i][j] == "#":
                total_squares += find_diagonal_tree(i,j,forest)
    return total_squares

def part_two():
    total_squares = 0
    for i in range(len(forest)):
        for j in range(len(forest[0])):
            if forest[i][j] == ".":
                continue
            elif forest[i][j] == "#":
                rotate_square(i,j)


