file = open("/Users/andyfang/Advent-1/input.txt").read().split("\n")

def if_statement_check(stack):
    if len(stack) > 3:
        comparing_val = int(stack.pop())
        comparison_op = stack.pop()
        curr_acc = stack.pop()
        if comparison_op == ">" and curr_acc > comparing_val:
            return True
        if comparison_op == "<" and curr_acc < comparing_val:
            return True
        else:
            return False
    else:
        return True

def if_statement_check_part2(stack, curr_acc):
    if len(stack) > 3:
        comparing_val = int(stack.pop())
        comparison_op = stack.pop()
        if comparison_op == ">" and curr_acc > comparing_val:
            return True
        if comparison_op == "<" and curr_acc < comparing_val:
            return True
        else:
            return False
    else:
        return True

def merge_intervals():
    pass

def part_two():
    intervals = [[2026, 2026]]
    count = 0
    for k in range(len(file)-1, -1, -1):
        instructions = file[k].split(" ")
        i = 2
        stack = []
        # Setting up the Stack
        while i < len(instructions):
            if instructions[i] == "if":
                i += 1
                while i < len(instructions):
                    stack.append(instructions[i])
                    i += 1
            else:
                if instructions[i] == "acc":
                    stack.append(2026)
                else:
                    stack.append(instructions[i])
            i += 1
        
        true_condition_met = False
        false_condition_met = False
        for interval in intervals:
            before_acc = 
            if if_statement_check_part2(stack, interval):
                true_condition_met = True

        
        count += 1
        if count == 2:
            break



def part_one():
    acc = 2026
    for line in file:
        instructions = line.split(" ")
        i = 2
        stack = []
        # Setting up the Stack
        while i < len(instructions):
            if instructions[i] == "if":
                i += 1
                while i < len(instructions):
                    if instructions[i] == "acc":
                        stack.append(acc)
                    else:
                        stack.append(instructions[i])
                    i += 1
            else:
                if instructions[i] == "acc":
                    stack.append(acc)
                else:
                    stack.append(instructions[i])
            i += 1

        # Solving the arithemitic and if statement check
        if if_statement_check(stack):
            val1 = int(stack.pop())
            oper = stack.pop()
            val2 = int(stack.pop())
            if oper == "+":
                acc = val2 + val1
            elif oper == "-":
                acc = val2 - val1
            elif oper == "*":
                acc = val2 * val1
            else:
                acc = val2 / val1
        return acc
    