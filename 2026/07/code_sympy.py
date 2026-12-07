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

print(input)

# PART 1

points = set()
for line in input:
    points.update(re.findall(r"\b[A-Z]+\b", line))

sympoints = {point: sym.Symbol(point) for point in points}

equations = []

for line in input:
    if "is at" in line:
        bla = line.split(" is at ")
        name = bla[0]
        position = int(bla[1].split(",")[0])+ int(bla[1].split(",")[1]) * sym.I
        equations.append(sym.Eq(sympoints[name], position))
    elif "is between" in line:
        bla = line.split(" is between ")
        name = bla[0]
        anchor1 = bla[1].split(" and ")[0]
        anchor2 = bla[1].split(" and ")[1]
        equations.append(sym.Eq(sympoints[name] * 2, sympoints[anchor1] + sympoints[anchor2]))
    elif "is" in line and "from" in line:
        bla = line.split(" ")
        name = bla[0]
        vector = int(bla[2].split(",")[0]) + int(bla[2].split(",")[1]) * sym.I
        anchor = bla[4]
        equations.append(sym.Eq(sympoints[name], sympoints[anchor] + vector))


variables = list(sympoints.values())
result = sym.linsolve(equations, variables)

solution = dict(zip(variables, next(iter(result))))


solution_1 = solution[sympoints["SHOVEL"]]
solution_1 = str(sym.re(solution_1)) + "," + str(sym.im(solution_1))

# ### SOLUTION 1
print("Part One : " + str(solution_1))

submit(solution_1, part="a", day=7, year=2026)



# # PART 2
solution_2 = solution[sympoints["X"]]
solution_2 = str(sym.re(solution_2)) + "," + str(sym.im(solution_2))


# ### SOLUTION 2
print("Part Two : " + str(solution_2))

submit(solution_2, part="b", day=7, year=2026)
