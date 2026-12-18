grid = []

with open("/Users/eshalohiya/advent-of-code/2026/day3/input.txt") as f:
    for line in f:
        row = []
        for char in line:
            if char == '.':
                row.append(0)
            else:
                row.append(1)
        grid.append(row)

n = len(grid)
count = 0

for i in range(n):
    for j in range(n):

print(count)