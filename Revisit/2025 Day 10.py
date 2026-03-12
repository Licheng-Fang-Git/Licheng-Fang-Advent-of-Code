file = open("aoc_input").read().split("\n")
total = 0

def backtrack(index, decisions, path, result, all_light):
    global min_buttons
    if path == indicator_lights:
            min_buttons = min(result, min_buttons)
            return
    elif result > min_buttons:
        return
    elif index >= len(decisions):
        return
    temp_path = path.copy()
    for lights in decisions[index+1:]:
        if lights in all_light:
            continue
        for press in lights:
            if path[press] == "#":
                path[press] = "."
            else:
                path[press] = "#"
        all_light.append(lights)
        backtrack(index + 1, decisions, path, result + 1, all_light)

        # for press in lights:
        #     if path[press] == "#":
        #         path[press] = "."
        #     else:
        #         path[press] = "#"
        all_light.pop()
        backtrack(index + 1, decisions, temp_path, result, all_light)
    return

for machine in file:
    print(machine)
    curly_braces, end_bracket, opening_paren = machine.find("{"), machine.find("]"), machine.find("(")
    indicator_lights = list(machine[1:opening_paren - 2])
    buttons = []
    one_button = []
    for b in machine[opening_paren:curly_braces - 1]:
        if b == "(" and one_button != []:
            buttons.append(one_button)
            one_button = []
        if b.isdigit():
            one_button.append(int(b))
    buttons.append(one_button)
    min_buttons = float("inf")
    backtrack(0, buttons, ["."] * len(indicator_lights), 0, [])
    print(buttons)
    total += min_buttons

print(total)

