import math

part1 = 0
part2 = 0

# Parse the input file, line by line
input = [line.strip() for line in open("day_08_test.txt", 'r')]

coordinates = []

def calculate_euclidean(point_a, point_b):
    x1, y1, z1 = point_a
    x2, y2, z2 = point_b
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2)

for box in input:
    x, y, z = tuple(map(int, box.split(",")))
    coordinates.append((x, y, z))

distances = {}

for i in range(len(coordinates)):
    for j in range(i + 1, len(coordinates)):
        distances[(coordinates[i], coordinates[j])] = calculate_euclidean(coordinates[i], coordinates[j])

print(dict(sorted(distances.items(), key=lambda item: item[1])))

print("Part 1:", part1)
print("Part 2:", part2)
