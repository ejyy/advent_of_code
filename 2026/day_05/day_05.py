part1 = 0
part2 = 0

# Parse the input file, splitting into chars for first line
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

print(input)

for button in input:
    new = push_button(5, button)
    print(new)

print("Part 1:", part1)
print("Part 2:", part2)
