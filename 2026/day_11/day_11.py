part1 = 2026
part2 = 0

# Parse the input file, line by line
input = [line.strip() for line in open("day_11_input.txt", 'r')]

instructions = []

for line in input:
    instruction = line.split("acc = ")[1]
    action, value, cond, symbol = None, 0, 0, None

    if "+" in instruction:
        action = "add"
        add_cond = instruction.split(" + ")[1]
        if "if" in add_cond:
            value_noint, conditional = add_cond.split(" if acc ")
            value = int(value_noint)
            symbol = ">" if (">" in conditional) else "<"
            cond = int(conditional[2:])
        else:
            value = int(add_cond)

    if "- acc" in instruction:
        action = "sub"
        sub_cond = instruction.split(" - ")
        value = int(sub_cond[0])
        if "if" in sub_cond[1]:
            conditional = sub_cond[1].split(" if acc ")[1]
            symbol = ">" if (">" in conditional) else "<"
            cond = int(conditional[2:])

    instructions.append((action, value, symbol, cond))

for instruction in instructions:
    action, value, symbol, cond = instruction
    if action == 'add':
        if symbol == ">":
            if part1 > cond:
                part1 += value
        elif symbol == "<":
            if part1 < cond:
                part1 += value
        else:
            part1 += value
    if action == 'sub':
        if symbol == ">":
            if part1 > cond:
                part1 = value - part1
        elif symbol == "<":
            if part1 < cond:
                part1 = value - part1
        else:
            part1 = value - part1

print("Part 1:", part1)
print("Part 2:", part2)
