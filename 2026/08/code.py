# Advent of Code Year 2026 Day 8 solution
# Author = brauni
# Date = 2026-12-08

import math
import re
import os
from aocd import submit
from aocd.models import Puzzle
puzzle = Puzzle(year=2026, day=8)


# with open(os.getcwd() + "/2026/08/example.txt", 'r') as f:
with open(os.getcwd() + "/AoC_private/2026/08/input.txt", 'r') as f:
    input = f.read()
    input = input.split("\n")
    # input = []
    # for line in f.readlines():
    # input.append(int(line))
    # input = [int(line) for line in f.readlines()]
    # input = [line for line in f.readlines()]

print(input)

# PART 1
solution_1 = 0

seed = input[0].split(": ")[1]
start = int(input[1].split(": ")[1])
length = int(input[2].split(": ")[1])

pw = input[0].split(": ")[1]

i = 0
while len(pw) <= start + length:
# for x in range(10):
    addition = pw[i:i + i +1]
    pw += addition[::-1]
    i += 1

solution_1 = pw[start-1:start-1 + length]

### SOLUTION 1
print("Part One : " + str(solution_1))

submit(solution_1, part="a", day=8, year=2026)

# PART 2
solution_2 = ""

def helper(pos, seed):
    step =  (math.isqrt(8 * (pos - len(seed)) + 1) - 1) // 2
    dest_start = (step*(step + 1)) // 2 + len(seed)
    constant = dest_start + step * 2
    new_pos = constant - pos
    return step, dest_start, new_pos

pos = 100000000000000 + start -1 

for i in range(length):
    p = pos + i
    while p >= len(seed):
        step, dest_start, new_pos = helper(p, seed)
        p = new_pos
    solution_2 += seed[p]

### SOLUTION 2
print("Part Two : " + str(solution_2))

# submit(solution_2, part="b", day=8, year=2026)
