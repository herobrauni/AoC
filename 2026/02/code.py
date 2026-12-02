# Advent of Code Year 2026 Day 2 solution
# Author = brauni
# Date = 2026-12-02

import re
import os
from itertools import combinations
from collections import Counter
from aocd import submit
from aocd.models import Puzzle
puzzle = Puzzle(year=2026, day=2)


# with open(os.getcwd() + "/2026/02/example.txt", 'r') as f:
with open(os.getcwd() + "/AoC_private/2026/02/input.txt", 'r') as f:
    input = f.read()

print(input)

# PART 1
solution_1 = 0

way = ['r', 'o', 'y', 'g', 'b', 'v']
index = {c: i for i, c in enumerate(way)}

def forward_dist(a, b):
    return (index[b] - index[a]) % len(way)

combos = {}
for a, b in combinations(way, 2):
    combos[a + b] = forward_dist(a, b)
    combos[b + a] = forward_dist(b, a)

def get_dist(pair):
    return combos[pair]

pos = 0
for i in range(len(input)):
    c = way[pos]
    distance = 6 if input[i] == c else get_dist(c + input[i])
    solution_1 += distance
    pos = (pos + distance) % len(way)

### SOLUTION 1
print("Part One : " + str(solution_1))

submit(solution_1, part="a", day=2, year=2026)



# PART 2
solution_2 = 0

char_count = Counter(input)
pos = 0

for i in range(len(input)):
    c = way[pos]
    best = c if c in char_count and char_count[c] > 0 else max(char_count, key=lambda l: (char_count[l] > 0, forward_dist(c, l)))
    char_count[best] -= 1
    distance = 6 if c == best else forward_dist(c, best)
    print(f"Current: {c}, Best: {best}, Distance: {distance}")
    solution_2 += distance
    pos = (pos + distance) % len(way)

### SOLUTION 2
print("Part Two : " + str(solution_2))

submit(solution_2, part="b", day=2, year=2026)
