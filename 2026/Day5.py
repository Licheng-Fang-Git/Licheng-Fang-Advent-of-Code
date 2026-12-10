from functools import cache
file = open("/Users/andyfang/Advent-1/input.txt").read().split(" ")

def apply_instruct(num, instruction):
    if "*" in instruction:
        idx = instruction.find("*") + 1
        num *= int(instruction[idx])

    elif "/" in instruction:
        idx = instruction.find("/") + 1
        num //= int(instruction[idx])

    elif "->" in instruction:
        num_lst = list(str(num))
        idx_change = instruction.find(">") + 1
        idx_target = instruction.find("[") + 1
        for i in range(len(num_lst)):
            if num_lst[i] == instruction[idx_target]:
                num_lst[i] = instruction[idx_change]
        s = ""
        for n in num_lst:
            s += n
        num = int(s)

    elif "oct" in instruction:
        octal_num = num % 8
        quotient = num // 8
        mul_ten = 0
        while quotient > 0:
            r = quotient % 8
            quotient //= 8
            octal_num = (octal_num / 10) + r
            mul_ten += 1
        num = octal_num * (10 ** mul_ten)
    
    elif "bksp" in instruction:
        num //= 10

    else:
        idx = instruction.find("[") + 1
        replace_num = instruction[idx]
        if num == 0:
            num = replace_num
        else:
            num = (num*10) + int(replace_num)

    return int(num)

memo = set()
distinct_nums = set()
    
def solve_one(buttons, num, depth):
    if depth >= 4:
        return num
    if (num, depth) in memo:
        return num
    
    for button in buttons:
        next_val = apply_instruct(num, button)
        solve_one(buttons, next_val, depth + 1)
        distinct_nums.add(next_val)

    return 0

@cache
def solve_two(num):
    if len(str(num)) >= 5:
        return 
    
    distinct_nums.add(num)

    for button in file:
        next_val = apply_instruct(num, button)
        if next_val in distinct_nums: continue
        solve_two(next_val)
        
    return

solve_two(0)
print(sum(distinct_nums))
