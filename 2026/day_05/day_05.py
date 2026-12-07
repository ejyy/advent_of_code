from itertools import product

part1 = 0
part2 = 0

# Parse the input file
input = [line.strip() for line in open("day_05_input.txt", "r")][0].split(" ")

def push_button(current_value, button):
    # Remove [ ] around button
    button = button.strip("[]")

    # [*A] = multiplication
    if button[0] == "*":
        return current_value * int(button[1:])

    # [/A] = division
    if button[0] == "/":
        return current_value // int(button[1:])

    # [A->B] = substitution
    if "->" in button:
        old, new = button.split("->")
        return int(str(current_value).replace(old, new))

    # [oct] = conversion to octal
    if button == "oct":
        return int(str(oct(current_value))[2:])

    # [bksp] = removal of last digit
    if button == "bksp":
        if current_value < 10:
            return 0
        else:
            return int(str(current_value)[:-1])

    # [A] = addition
    return int(str(current_value) + button)

# Maximum of 3 button pushes

potential_numbers = set()

for length in range(1, 4):
    for combination in product(input, repeat=length):
        running_total = 0

        for button in combination:
            running_total = push_button(running_total, button)

        potential_numbers.add(running_total)

print("Part 1:", sum(potential_numbers))
print("Part 2:", part2)
