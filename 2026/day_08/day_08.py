part2 = 0

# Parse the input file
input = [line.strip() for line in open("day_08_input.txt", 'r')]

# Extract the relevant variables
pass_seed = input[0].split("Seed: ")[1]
pass_start = int(input[1].split("Password start: ")[1])
pass_length = int(input[2].split("Password length: ")[1])
desired_length = pass_start + pass_length

part1 = pass_seed
i = 0

# Build the string, including the reversal
while len(part1) <= desired_length:
    part1 += part1[i:2*i+1][::-1]
    i += 1

# For part 2, need to predict arbitrary positions, rather than building

print("Part 1:", part1[pass_start-1:(desired_length)-1])
print("Part 2:", part2)
