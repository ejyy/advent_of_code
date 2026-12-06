import networkx as nx

part1 = 0
part2 = 0

# Parse the input file, splitting into chars for first line
input = [line.strip() for line in open("day_06_input.txt", 'r')]

G = nx.Graph()

# Part 1
for command in input:
    nodes = command.split('-')
    for destination in nodes[1].split(','):
        G.add_edge(nodes[0], destination)

print("Part 1:", nx.centroid(G))
print("Part 2:", part2)
