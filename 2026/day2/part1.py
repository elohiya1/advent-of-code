distance_traveled = 0
char_map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
last_char = 'r'

with open("/Users/eshalohiya/advent-of-code/2026/day2/input.txt") as f:
    for line in f:
        for char in line:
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