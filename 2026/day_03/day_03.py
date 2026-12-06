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
        # Pick two trees
        row_i, column_i = coordinates[i]
        row_j, column_j = coordinates[j]

        # Calculate vector A -> B
        delta_row = row_j - row_i
        delta_column = column_j - column_i

        # Try both 90-degree rotations (pair of points can form a square on either side of the line connecting them)
        rotations = [(-delta_column, delta_row), (delta_column, -delta_row)]

        for rotated_row, rotated_column in rotations:
            # Calculate remaining two corners
            row_k, column_k = row_i + rotated_row, column_i + rotated_column
            row_l, column_l = row_j + rotated_row, column_j + rotated_column

            # Check whether both corners contain trees
            if (row_k, column_k) in coordinates and (row_l, column_l) in coordinates:
                part2 += 1

print("Part 1:", part1)
print("Part 2:", part2 // 4) # Each side counted, so divide by 4
