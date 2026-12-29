file = open("/Users/andyfang/Advent-1/large_input.txt").read().split("\n")

coordinates = {}
for line in file:
    is_wrd = line.find("is") + 1
    info = line[is_wrd:].split(" ")
    letter = line[:is_wrd-1]
    shovel_found = False
    while shovel_found:
        if "at" in info:
            coords = tuple(i[-1].split(","))
            coordinates[letter] = coords
        elif "+" or "-" in info:
            from_letter = i[-1]
            if from_letter in coordinates:
                x,y = coordinates[from_letter]
                coordinates[letter] = (x,y)
        elif letter == "shovel":
            first_letter = line[-1]
            second_letter = line[-3]
            if first_letter and second_letter in coordinates:
                x1,y1 = coordinates[first_letter]
                x2,y2 = coordinates[second_letter]
                x3 = (x1+x2) // 2
                y3 = (y1+y2) // 2
        
        


    
