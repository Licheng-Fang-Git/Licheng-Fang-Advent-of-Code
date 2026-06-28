file = open("../input").read().split("\n")
grid=[]
pos = []
obs = []
for index, line in enumerate(file):
    one_row = list(line)
    grid.append(one_row)
    if "@" in one_row:
        pos = [index, one_row.index("@")]
    if '#' in one_row:
        obs = [index, one_row.index('#')]

sequence = [(-1,0),(-1,0),(-1,0), (0,1),(0,1),(0,1), (1,0),(1,0),(1,0), (0,-1), (0,-1), (0,-1)]
visit = {(pos[0], pos[1]), (obs[0], obs[1])}
print(pos)
def part_one():
    seq_step = 0

    while grid[pos[0]][pos[1]] != '#':
        y = pos[0] + sequence[seq_step % 4][0]
        x = pos[1] + sequence[seq_step % 4][1]
        if (y,x) in visit:
            seq_step += 3
            continue
        visit.add((y,x))
        pos[0], pos[1] = y,x
        seq_step += 1
    return len(visit)-1

def part_two():
    seq_step = 0
    steps = 0
    while (obs[0]-1,obs[1]) not in visit or (obs[0],obs[1]+1) not in visit or (obs[0]+1,obs[1]) not in visit or (obs[0],obs[1]-1) not in visit:
        traverse()
        print()
        y = pos[0] + sequence[seq_step % 4][0]
        x = pos[1] + sequence[seq_step % 4][1]
        if (y,x) in visit:
            seq_step += 1
            continue
        visit.add((y,x))
        pos[0], pos[1] = y,x
        seq_step += 1
        steps += 1
    return steps
def traverse():
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if (i,j) in visit: continue
            if (i-1,j) in visit and (i,j+1) in visit and (i+1,j) in visit and (i,j-1) in visit:
                visit.add((i,j))

print(part_two())