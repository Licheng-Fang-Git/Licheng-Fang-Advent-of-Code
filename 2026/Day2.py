file = open("/Users/andyfang/Advent-1/input").read()
ways_points = ["r", "o", "y", "g", "b", "v"]

def part_one(program):
    idx = 0
    total_distance = 0
    prev_idx = 0
    for letter in program:
        distance = 0
        while ways_points[idx % len(ways_points)] != letter or prev_idx == idx:
            distance += 1
            idx += 1
        prev_idx = idx
        total_distance += distance
    return total_distance

def part_two():
    program_set = set()
    dictionary = {}
    arranged_program = ""
    for letter in file:
        if letter in dictionary:
            dictionary[letter] += 1
        else:
            dictionary[letter] = 1
        program_set.add(letter)
    idx = 0
    
    while program_set:
        for i in range(6,-1,-1):
            color = ways_points[(idx+i) % len(ways_points)]
            if color in program_set:
                print(color, (idx+i) % len(ways_points))
                arranged_program += color * dictionary[color]
                program_set.remove(color)
                idx += i
                break
        
    return part_one(arranged_program)

print(part_two())
