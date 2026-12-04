grid = [list(x) for x in open("input.txt").read().split('\n')]

R = len(grid)
C = len(grid[0])

p1ans = 0
p2ans = 0
for i in range(R):
    for j in range(C):
        for s in range(1, C - j):
            for r in range(j + 1):
                if i + r + s >= R:
                    break
                if "#" == grid[i][j] == grid[i+ r][j+s] == grid[i+r+s][j+s-r] == grid[i+s][j-r]:
                    if r == 0:
                        p1ans += 1
                    p2ans += 1

print("Part 1:", p1ans)
print("Part 2:", p2ans)