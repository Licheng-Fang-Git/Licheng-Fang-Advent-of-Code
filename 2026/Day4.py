file = open("/Users/andyfang/Advent-1/input").read().split("\n")

for line in file:
    len_barcode = len(line)
    instruction_found = False
    instruction_len = 1
    while instruction_found:
        