# Advent of Code Year 2026 Day 7 solution
# Author = brauni
# Date = 2026-12-07

import re
import os
import sympy as sym
from aocd import submit
from aocd.models import Puzzle
puzzle = Puzzle(year=2026, day=7)


# with open(os.getcwd() + "/2026/07/example.txt", 'r') as f:
with open(os.getcwd() + "/AoC_private/2026/07/input.txt", 'r') as f:
    input = f.read()
    input = input.split("\n")
    # input = []
    # for line in f.readlines():
    # input.append(int(line))
    # input = [int(line) for line in f.readlines()]
    # input = [line for line in f.readlines()]

print(input)

# PART 1
instructions = {}
known = {}

for line in input:
    if "is at" in line:
        bla = line.split(" is at ")
        name = bla[0]
        position = complex(int(bla[1].split(",")[0]), int(bla[1].split(",")[1]))
        known[name] = position
    elif "is between" in line:
        bla = line.split(" is between ")
        name = bla[0]
        anchor1 = bla[1].split(" and ")[0]
        anchor2 = bla[1].split(" and ")[1]
        instructions[name] = ("between", anchor1, anchor2)
    elif "is" in line and "from" in line:
        bla = line.split(" ")
        name = bla[0]
        vector = complex(int(bla[2].split(",")[0]), int(bla[2].split(",")[1]))
        anchor = bla[4]
        instructions[name] = ("from", vector, anchor)


def resolve(name):
    if name in known:
        return known[name]
    elif name in instructions:
        operation = instructions[name][0]
        if operation == "between":
            anchor1 = instructions[name][1]
            anchor2 = instructions[name][2]
            pos1 = resolve(anchor1)
            pos2 = resolve(anchor2)
            position = (pos1 + pos2) / 2
            known[name] = position
            return position
        elif operation == "from":
            vector = instructions[name][1]
            anchor = instructions[name][2]
            pos_anchor = resolve(anchor)
            position = pos_anchor + vector
            known[name] = position
            return position


solution_1 = resolve("SHOVEL")
solution_1 = str(int(solution_1.real)) + "," + str(int(solution_1.imag))

# ### SOLUTION 1
print("Part One : " + str(solution_1))

submit(solution_1, part="a", day=7, year=2026)



# # PART 2
solution_2 = resolve("X")
solution_2 = str(int(solution_2.real)) + "," + str(int(solution_2.imag))


# ### SOLUTION 2
print("Part Two : " + str(solution_2))

# submit(solution_2, part="b", day=7, year=2026)
