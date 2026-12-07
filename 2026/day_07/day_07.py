part1 = 0
part2 = 0

# Parse the input file
input = [line.strip() for line in open("day_07_input.txt", 'r')]

coordinates = {}
betweens = {}
relatives = {}

# Part 1
for command in input:
    # Extract directly given coordinates
    if "is at" in command:
        name, nums = command.split(" at ")
        x, y = map(int, nums.split(","))
        coordinates[name[:-3]] = (x, y)

    # Extract betweens
    if "between" in command:
        origin, subsequent = command.split(" is between ")
        betweens[origin] = tuple(subsequent.split(" and "))

    # Extract relatives
    if "from" in command:
        details, from_where = command.split(" from ")
        origin, coords = details.split(" is ")
        x, y = map(int, coords.split(","))
        relatives[origin] = (x, y, from_where)

while relatives or betweens:
    progress = False

    for origin, (x, y, from_where) in list(relatives.items()):
        if from_where in coordinates:
            retrieved_x, retrieved_y = coordinates[from_where]
            coordinates[origin] = (retrieved_x + x, retrieved_y + y)
            del relatives[origin]
            progress = True

    for origin, (a, b) in list(betweens.items()):
        if (a in coordinates) and (b in coordinates):
            x1, y1 = coordinates[a]
            x2, y2 = coordinates[b]
            coordinates[origin] = ((x1 + x2) // 2, (y1 + y2)//2)
            del betweens[origin]
            progress = True

    if not progress:
        break

print("Part 1:", coordinates['SHOVEL'])
print("Part 2:", part2)
