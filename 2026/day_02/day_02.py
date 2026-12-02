from collections import Counter

part1 = 0
part1_position = "r"

part2 = 0
part2_position = "r"

# Fixed pattern of travel (circular array)
pattern = ['r', 'o', 'y', 'g', 'b', 'v']

# Parse the input file, splitting into chars for first line
input = [list(line.strip()) for line in open("day_02_input.txt", 'r')][0]

def calc_distance(command, position):
    distance = (pattern.index(command) - pattern.index(position)) % len(pattern)
    if command == position:
        distance += len(pattern)
    return distance

# Part 1
for command in input:
    part1 += calc_distance(command, part1_position)
    part1_position = command

# Part 2
counter = Counter(input)

for command in ['r', 'v', 'b', 'g', 'y', 'o']:
    for x in range(counter[command]):
        part2 += calc_distance(command, part2_position)
        part2_position = command

print("Part 1:", part1)
print("Part 2:", part2)
