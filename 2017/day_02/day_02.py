from itertools import combinations

part1 = 0
part2 = 0

# Parse the input file, line by line
input = [line.strip() for line in open("day_02_input.txt", 'r')]

for line in input:
    vals = list(map(int, line.split("\t")))

    # Part 1
    diff = max(vals) - min(vals)
    part1 += diff

    # Part 2
    comb = combinations(vals, 2)
    for i in comb:
        # Ensure the larger number first
        i = tuple(sorted(i, reverse=True))
        if i[0] % i[1] == 0:
            part2 += int(i[0] / i[1])

print("Part 1:", part1)
print("Part 2:", part2)
