file = open("../input").read().split("\n")
test_area_min, test_area_max = 200000000000000, 400000000000000
total = 0
for i in range(len(file)):
    line = file[i].split("@")
    px1, py1, pz1 = map(int,line[0].split(", "))
    vx1, vy1, vz1 = map(int,line[1].split(", "))
    pxo1, pyo1 = px1 + vx1, py1 + vy1
    m1 = (pyo1 - py1) / (pxo1 - px1)

    for j in range(i+1, len(file)):
        print(file[i])
        print(file[j])
        line = file[j].split("@")
        px2, py2, pz2 = map(int, line[0].split(", "))
        vx2, vy2, vz2 = map(int, line[1].split(", "))
        pxo2, pyo2 = px2 + vx2, py2 + vy2
        m2 = (pyo2 - py2) / (pxo2 - px2)
        if m2 - m1 == 0:
            continue
        x = ((m1 * -px1 + py1) - (m2 * -px2 + py2)) / (m2 - m1)
        y = m1 * (x - px1) + py1
        print(x, y)
        print()
        if (vx1 < 0 and x > px1) or (vx1 > 0 and x < px1):
            continue
        if (vx2 < 0  and x > px2) or (vx2 > 0 and x < px2):
            continue
        if test_area_min <= x <= test_area_max and test_area_min <= y <= test_area_max:
            print("in above")
            total += 1
        print()

print(total)


