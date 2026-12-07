from itertools import permutations, pairwise

part1 = 0
part2 = 0

# Parse the input file, line by line
input = [line.strip() for line in open("day_09_input.txt", 'r')]

distances = {}
all_places = set()
routes = {}

for line in input:
    places, distance = line.split(" = ")
    a, b = places.split(" to ")

    all_places.update([a, b])
    distances[(a, b)] = int(distance)
    distances[(b, a)] = int(distance)

for i in permutations(all_places):
    total_distance = 0
    for a, b in pairwise(list(i)):
        total_distance += distances[(a, b)]
    routes[i] = total_distance

part1 = min(routes.items(), key=lambda x: x[1])[1]
part2 = max(routes.items(), key=lambda x: x[1])[1]

print("Part 1:", part1)
print("Part 2:", part2)
