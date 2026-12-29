file = open("/Users/andyfang/Advent-1/input.txt").read().split("\n")

grid = []
obstacles = []
i = 0
j = 0
for line in file:
    row = []
    for val in line:
        j += 1
        row.append(val)
        if val == "#":
            obstacles.append((i,j))
    grid.append(row)
    i += 1
    j = 0

def part_one():
    grid[0][0] = "F"
    grid[0][len(grid[0])-1] = "7"
    grid[len(grid)-1][0] = "L"
    grid[len(grid)][len(grid)-1] = "J"
    