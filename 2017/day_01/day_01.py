part1 = 0
part2 = 0

# Parse the input file, char by char
input = [list(line.strip()) for line in open("day_01_input.txt", 'r')][0]

for i, digit in enumerate(input):
    if digit == input[(i + 1) % len(input)]:
        part1 += int(digit)

    if digit == input[(i + len(input)//2) % len(input)]:
        part2 += int(digit)

print("Part 1:", part1)
print("Part 2:", part2)
