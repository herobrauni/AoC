# Advent of Code Year 2026 Day 1 solution
# Author = brauni
# Date = 2026-12-01

import re
import os
from aocd import submit
from collections import Counter
from aocd.models import Puzzle
puzzle = Puzzle(year=2026, day=1)


# with open(os.getcwd() + "/2026/01/example.txt", 'r') as f:
with open(os.getcwd() + "/AoC_private/2026/01/input.txt", 'r') as f:
    input = []
    for line in f.readlines():
        input.append(int(line))
    # input = [int(line) for line in f.readlines()]
    # input = [line for line in f.readlines()]

print(input)

# PART 1
solution_1 = 0

most_common = Counter(input).most_common()

print(most_common)

solution_1 = most_common[0][0] * most_common[1][0] * most_common[2][0]

### SOLUTION 1
print("Part One : " + str(solution_1))

submit(solution_1, part="a", day=1, year=2026)



# PART 2
solution_2 = 0

solution_2 = most_common[-1][0] * most_common[-2][0] * most_common[-3][0]

### SOLUTION 2
print("Part Two : " + str(solution_2))

submit(solution_2, part="b", day=1, year=2026)
