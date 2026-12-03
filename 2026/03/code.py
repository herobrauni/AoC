# Advent of Code Year 2026 Day 3 solution
# Author = brauni
# Date = 2026-12-03

import re
import os
from aocd import submit
from aocd.models import Puzzle
puzzle = Puzzle(year=2026, day=3)


# with open(os.getcwd() + "/2026/03/example.txt", 'r') as f:
with open(os.getcwd() + "/AoC_private/2026/03/input.txt", 'r') as f:
    input = f.read()
    input = input.split("\n")
    # input = []
    # for line in f.readlines():
    # input.append(int(line))
    # input = [int(line) for line in f.readlines()]
    # input = [line for line in f.readlines()]

print(input)

grid = {complex(x, y): c for y, line in enumerate(input) for x, c in enumerate(line)}
print(grid)
points = {c for c in grid if grid[c] == '#'}

# PART 1
solution_1 = 0

for c in points:
    i = 1
    while True:
        # print(i, c, c+complex(i, 0), c+complex(0, i), c+complex(i, i))
        if c+complex(i, 0) not in grid.keys() or c+complex(0, i) not in grid.keys() or c+complex(i, i) not in grid.keys():
            break
        elif c+complex(i, 0) in points and c+complex(0, i) in points and c+complex(i, i) in points:
            # print(i, c, c+complex(i, 0), c+complex(0, i), c+complex(i, i))
            solution_1 += 1
        i += 1            

### SOLUTION 1
print("Part One : " + str(solution_1))

submit(solution_1, part="a", day=3, year=2026)



# PART 2
solution_2 = 0


squares = set()

for a in points:
    for b in points:
        if a == b:
            continue
        # just check right or down
        if not (b.real > a.real or b.imag > a.imag):
            continue

        v = b - a # vector from a to b
        for rot in (1j, -1j):
            c = b + rot * v
            d = a + rot * v
            if c in points and d in points:
                squares.add(frozenset((a, b, c, d)))

solution_2 = len(squares)

### SOLUTION 2
print("Part Two : " + str(solution_2))

submit(solution_2, part="b", day=3, year=2026)
