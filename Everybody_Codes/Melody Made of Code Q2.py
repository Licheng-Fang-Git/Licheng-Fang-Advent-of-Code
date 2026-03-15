file = open("../input").read().split("\n")
grid=[]
pos = []
for index, line in enumerate(file):
    one_row = list(line)
    grid.append(one_row)
    if "@" in one_row:
        pos = [index, one_row.index("@")]

sequence = [(-1,0), (0,1), (1,0), (0,-1)]
seq_step = 0
visit = {(pos[0], pos[1])}

while grid[pos[0]][pos[1]] != '#':
    y = pos[0] + sequence[seq_step % 4][0]
    x = pos[1] + sequence[seq_step % 4][1]
    if (y,x) in visit:
        seq_step += 1
        continue
    visit.add((y,x))
    pos[0], pos[1] = y,x
    seq_step += 1

print(len(visit))