# Advent of Code Year 2026 Day 4 solution
# Author = brauni
# Date = 2026-12-04

import os
from aocd import submit
from aocd.models import Puzzle
puzzle = Puzzle(year=2026, day=4)


# with open(os.getcwd() + "/2026/04/example.txt", 'r') as f:
with open(os.getcwd() + "/AoC_private/2026/04/input.txt", 'r') as f:
    input = f.read()
    input = input.split("\n")

print(input)

def bla(s):
    n = len(s)
    for p in range(1, n): # p is the print size
        conflict = False
        for r in range(p):
            seen = None
            for i in range(r, n, p):
                ch = s[i]
                if ch == '?':
                    continue
                if seen is None:
                    seen = ch
                elif ch != seen:
                    conflict = True
                    break
            if conflict:
                break
        if not conflict:
            return p
    return n # worst case just print the whole thing

# PART 1
solution_1 = 0


for line in input:
    p = bla(line)
    solution_1 += p

### SOLUTION 1
print("Part One : " + str(solution_1))

submit(solution_1, part="a", day=4, year=2026)


# PART 2
solution_2 = 0

input_2 = ''.join(input)

p = bla(input_2)
solution_2 = p

### SOLUTION 2
print("Part Two : " + str(solution_2))

submit(solution_2, part="b", day=4, year=2026)
