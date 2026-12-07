import re

part1 = 0
part2 = 0

# Parse the input file, line by line
input = [line.strip() for line in open("day_13_test.txt", 'r')]

scores = {}

def parse_input(line):
    person_a, rest = line.split(" would ")
    amount = int(re.compile(r"[0-9]+").search(rest).group())
    amount = -amount if rest[:4] == "lose" else amount
    person_b = line.split(" happiness units by sitting next to ")[1][:-1]
    return person_a, person_b, amount

for line in input:
    a, b, amount = parse_input(line)
    if a not in scores:
        scores[a] = {}
    scores[a][b] = amount

print(scores)

print("Part 1:", part1)
print("Part 2:", part2)
