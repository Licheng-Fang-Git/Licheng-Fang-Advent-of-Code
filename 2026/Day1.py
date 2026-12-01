file = open("/Users/andyfang/Advent-1/input").read().split("\n")

dictionary = {}
for line in file:
    if line in dictionary:
        dictionary[line] += 1
    else:
        dictionary[line] = 0

lst_ids = []
for key in dictionary:
    lst_ids.append((dictionary[key], key))
lst_ids.sort()

def part_one(lst_ids):
    ans = 1
    for i in range(len(lst_ids)-1, len(lst_ids)-4, -1):
        ans *= int(lst_ids[i][1])
    return ans

def part_two(lst_ids):
    ans = 1
    for i in range(3):
        ans *= int(lst_ids[i][1])
    return ans

print(part_two(lst_ids))