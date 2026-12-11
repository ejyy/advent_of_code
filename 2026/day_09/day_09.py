from collections import deque

part1 = 0
part2 = 0

# Parse the input file
input = [list(line.strip()) for line in open("day_09_test.txt", 'r')]

# Exploratory vectors in format row, column (N, E, S, W)
nesw_vectors = [(-1, 0), (0, 1), (1, 0), (0, -1)]

# Deque of nodes needing 'fixing'
to_fix = deque()

# Out-of-bounds checker (ensure not going beyond index of input grid)
def check_oob(row, column):
    return row < 0 or row >= len(input) or column < 0 or column >= len(input[0])

def check_collision(row, column):
    return check_oob(row, column) or input[row][column] == '#'

def check_turn(row, column):
    return input[row][column] in ['F', '7', 'L', 'J']

def find_corner(row, column):
    directions = [
        check_collision(row + d_row, column + d_column)
        for d_row, d_column in nesw_vectors
    ]

    corners = {
        (True, False, False, True): "F",  # Collision N + W
        (True, True, False, False): "7",  # Collision N + E
        (False, False, True, True): "L",  # Collision S + W
        (False, True, True, False): "J",  # Collision S + E
    }

    return corners.get(tuple(directions))

def build_bridges(row, column):
    directions = [
        check_collision(row + d_row, column + d_column)
        for d_row, d_column in nesw_vectors
    ]

    # TODO from here

# Process grid, row by row
for row_k, row_v in enumerate(input):
    # Process grid, column by column
    for column_k, cell in enumerate(row_v):
        # Add broken cells to to_fix set
        if cell == ".":
            to_fix.append((row_k, column_k))

while to_fix:
    progress = False
    items_to_check = len(to_fix)

    for _ in range(items_to_check):
        x, y = to_fix.popleft()
        corner = find_corner(x, y)

        if corner:
            input[x][y] = corner
            progress = True
        else:
            to_fix.append((x, y))

    if not progress:
        break

# Process grid, row by row
for row in input:
    print("".join(row))

print("Part 1:", part1)
print("Part 2:", part2)
