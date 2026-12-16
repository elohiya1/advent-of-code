char_freqs = {}
count = 0

with open("/Users/eshalohiya/advent-of-code/2026/day2/input.txt") as f:
    for line in f:
        for char in line:
            char_freqs[char] = char_freqs.get(char, 0) + 1
            count += 1

value_to_char = {0: 'r', 1: 'o', 2: 'y', 3: 'g', 4: 'b', 5: 'v'}
new_order = []

for r in range(char_freqs['r']):
    new_order.append('r')

for other in range(5, 0, -1):
    if value_to_char[other] in char_freqs:
        for count in range(char_freqs[value_to_char[other]]):
            new_order.append(value_to_char[other])

distance_traveled = 0
last_char = 'r'
char_map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

for char in new_order:
    if char == last_char:
        distance_traveled += 6
        last_char = char
    elif char_map[last_char] < char_map[char]:
        distance_traveled += char_map[char] - char_map[last_char]
        last_char = char
    else:
        distance_traveled += (6 - char_map[last_char]) + char_map[char]
        last_char = char

print(distance_traveled)