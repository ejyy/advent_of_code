part1 = 0
part2 = 0

# Parse the input file, splitting into chars for first line
input = [line.strip() for line in open("day_03_input.txt", 'r')]

# Out-of-bounds checker (ensure not going beyond index of input grid)
def check_oob(row, column):
    return row < 0 or row >= len(input) or column < 0 or column >= len(input[0])

coordinates = []

# Process grid, row by row
for row_k, row_v in enumerate(input):
    # Process grid, column by column
    for column_k, cell in enumerate(row_v):
        # If cell is a '#', start looking for squares
        if cell == "#":
            coordinates.append((row_k, column_k))
            # Find all subsequent '#' on that row
            for new_column in range(column_k + 1, len(input[0])):
                if row_v[new_column] == '#':
                    # Compute difference between current and subsequent '#'
                    delta = new_column - column_k

                    # Out of bounds checking
                    if check_oob(row_k + delta, column_k) or check_oob(row_k + delta, column_k + delta):
                        continue

                    # If LL and LR both '#', then square is valid
                    if input[row_k + delta][column_k] == '#' and input[row_k + delta][column_k + delta] == '#':
                        part1 += 1

# Part 2 - need to think in vectors relative to every other point
for i in range(len(coordinates)):
    for j in range(i + 1, len(coordinates)):
        vector = tuple(x - y for x, y in zip(coordinates[j], coordinates[i]))
        print(coordinates[i], " -> ", coordinates[j], "Vec: ", vector)

print("Part 1:", part1)
print("Part 2:", part2)
