file = open("aoc_input").read().split("\n")
moons = {}
for i in range(len(file)):
    moons[i] = []
    for mn in file[i][1:-1].split(", "):
        moons[i].append(int(mn[2:]))
    for _ in range(3):
        moons[i].append(0)

def apply_gravity():
    global moons
    new_moon_pos = {}
    for m in moons:
        new_moon_pos[m] = []
        velocities = [0, 0, 0]
        for om in moons:
            if m == om: continue
            for j in range(3) :
                if moons[m][j] < moons[om][j]:
                    velocities[j] += 1
                elif moons[m][j] > moons[om][j]:
                    velocities[j] -= 1
        l = 0
        for v in range(3,6):
            new_moon_pos[m].insert(l,moons[m][v-3] +(moons[m][v] + velocities[v-3]))
            new_moon_pos[m].append(moons[m][v] + velocities[v-3])
            l += 1
    return new_moon_pos

def solve_one():
    global moons
    for _ in range(1000):
        moons = apply_gravity().copy()

    total_energy = 0
    for m in moons:
        pot = sum([abs(pos) for pos in moons[m][0:3]])
        kin = sum([abs(vel) for vel in moons[m][3:]])
        total_energy += pot * kin
    return total_energy


print(solve_one())
