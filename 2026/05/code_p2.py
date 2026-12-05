# Advent of Code Year 2026 Day 5 solution
# Author = brauni
# Date = 2026-12-05

import sys
sys.setrecursionlimit(20000) # hehehehe
import re
import os
import itertools
from aocd import submit
from aocd.models import Puzzle
puzzle = Puzzle(year=2026, day=5)


# with open(os.getcwd() + "/2026/05/example.txt", 'r') as f:
with open(os.getcwd() + "/AoC_private/2026/05/input.txt", 'r') as f:
    input = f.read()
    input = [s for s in re.split(r"[\[\],\s]+", input) if s]

print(input)
BUTTONS = input

p1 = set()

def button_press(inp):
    if inp in p1:
        return
    if len(str(inp)) > 4:
        return
    p1.add(inp)
    for button in BUTTONS:
        match button:
            case b if b.startswith("*"):
                res = inp * int(b[1:])
            case b if b.startswith("/"):
                res = inp // int(b[1:])
            case b if "->" in b:
                a, b_ = b.split("->")
                res = int(str(inp).replace(a, b_))
            case "oct":
                res = int(oct(inp)[2:])
            case "bksp":
                s = str(inp)
                res = int(s[:-1]) if len(s) > 1 else 0
            case _:
                if inp == 0:
                    res = int(button)
                else:
                    res = int(str(inp) + button)
        button_press(res)

button_press(0)

# PART 2
# solution_2 = 0

solution_2=sum([int(x) for x in p1])


### SOLUTION 2
print("Part Two : " + str(solution_2))

submit(solution_2, part="b", day=5, year=2026)
