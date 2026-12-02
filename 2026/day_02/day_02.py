part1 = 0
part1_position = "r"

part2 = 0

# Fixed pattern of travel (circular array)
pattern = ['r', 'o', 'y', 'g', 'b', 'v']

# Parse the input file, splitting into chars for first line
input = [list(line.strip()) for line in open("day_02_input.txt", 'r')][0]

# Interate through input, character by character
for command in input:
    distance = (pattern.index(command) - pattern.index(part1_position)) % len(pattern)
    if command == part1_position:
        distance += len(pattern)

    # print(
    #     f"Current: {part1_position} (pos {pattern.index(part1_position)}) | "
    #     f"Command: {command} (pos {pattern.index(command)}) | "
    #     f"Distance: {distance}"
    # )

    part1_position = command
    part1 += distance

print("Part 1:", part1)
print("Part 2:", part2)
