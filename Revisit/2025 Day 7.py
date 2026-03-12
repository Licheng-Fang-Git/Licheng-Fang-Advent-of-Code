from collections import deque
from functools import cache

file = open("aoc_input").read().split("\n")
grid = [ [file[i][j] for j in range(len(file[i]))] for i in range(len(file))]
dp = [[0] * len(grid[0]) for _ in range(len(grid))]
s = [(i,j) for i in range(len(grid)) for j in range(len(grid[i])) if grid[i][j] == "S"]

def solve_two():
    sr,sc = s[0]
    dq = deque([(sr,sc)])
    while dq:
        r,c = dq.popleft()
        print(r,c)
        if r >=  len(grid):
            dq.clear()
            continue

        if grid[r][c] == "^":
            dp[r][c+1] = dp[r-1][c] + 1
            dp[r][c-1] = dp[r-1][c] + 1

            dq.append((r + 1, c + 1))
            dq.append((r + 1, c - 1))
        else:
            if r - 1 >= 0:
                dp[r][c] = dp[r-1][c]
            dq.append((r + 1, c))

        for row in dp:
            print(row)
        print()



solve_two()