from collections import Counter
from itertools import permutations

part1 = 0
part2 = 0

# Parse the input file, line by line
input = [line.strip() for line in open("day_04_test.txt", 'r')]

for line in input:
    words = line.split(" ")
    word_counter = Counter(words)

    # Invalid if any have count != 1
    if word_counter.most_common()[0][1] == 1:
        part1 += 1

    # Anagram generator
    for word in words:
        anagrams = ["".join(p) for p in permutations(list(word))]

print("Part 1:", part1)
print("Part 2:", part2)
