counts = {}

with open("/Users/eshalohiya/advent-of-code/2026/day1/input.txt") as f:
  for line in f:
    x = int(line)
    counts[x] = counts.get(x, 0) + 1

sorted_desc = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))
id_list = list(sorted_desc)[:3]

print(id_list[0] * id_list[1] * id_list[2])
