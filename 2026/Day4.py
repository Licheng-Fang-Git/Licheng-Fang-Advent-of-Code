file = open("/Users/andyfang/Advent-1/input.txt").read().split("\n")

def check_match(instruction_length, line):
    n = len(line)
    ok = [False] * n
    for i,c in enumerate(line):
        if ok[i]:
            continue

        if c == "?":
            continue

        for j in range(i, n, instruction_length):
            if line[j] != "?" and line[j] !=  c:
                return False
            ok[j] = True

    return True

total = 0
for line in file:
    len_barcode = len(line)
    instruction_found = True
    instruction_len = 1

    while instruction_found:
        if check_match(instruction_len, line):
            total += instruction_len
            instruction_found = not instruction_found
        instruction_len += 1
print(total)


    