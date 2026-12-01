from collections import Counter
import math

part1 = 0
part2 = 0

# Parse the input file, line by line
input = [line.strip() for line in open("day_01_input.txt", 'r')]

# Parse the items into a list sorted by frequency
most_common = [int(item[0]) for item in Counter(input).most_common()]

# Multiply 3 most common items together
part1 = math.prod(most_common[0:3])

# Multiply 3 least common items together
part2 = math.prod(most_common[-3:])

print("Part 1:", part1)
print("Part 2:", part2)
