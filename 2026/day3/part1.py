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
        for side_length in range(1, min(n - i, n - j)):
            if grid[i][j] == 1 and grid[i + side_length][j] == 1 and grid[i][j + side_length] == 1 and grid[i + side_length][j + side_length] == 1:
                count += 1

print(count)