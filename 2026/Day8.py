file = open("/Users/andyfang/Advent-1/input.txt").read().split("\n")

seed = file[0].split(": ")[1]
start = int(file[1].split(": ")[1]) + 100000000000000
pass_len = int(file[2].split(": ")[1])
pos = 0
step = 0
while len(seed) < (start + pass_len):
    reverse_string = ""
    for i in range(pos + step, pos-1, -1):
        reverse_string += seed[i]
    seed += reverse_string
    pos += 1
    step += 1
    print(seed, step)
print(start)
print(seed[start-1:(start + pass_len)-1])