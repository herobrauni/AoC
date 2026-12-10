# Advent of Code Year 2026 Day 9 solution
# Author = brauni
# Date = 2026-12-09

import re
import os
from aocd import submit
from aocd.models import Puzzle
puzzle = Puzzle(year=2026, day=9)


# with open(os.getcwd() + "/2026/09/example.txt", 'r') as f:
with open(os.getcwd() + "/AoC_private/2026/09/input.txt", 'r') as f:
    input = f.read()
    input = input.split("\n")

grid = {complex(x, y): char for y, line in enumerate(input) for x, char in enumerate(line)}

def print_grid(grid):
    width = max(int(p.real) for p in grid) + 1
    height = max(int(p.imag) for p in grid) + 1
    for y in range(height):
        print("".join(str(grid.get(complex(x, y), " ")) for x in range(width)))


dots = {pos for pos, char in grid.items() if char == "."}
all_but_blocks = sum(1 for x in grid if grid[x] != '#')

# PART 1
solution_1 = 0

def check(grid,pos):
    up, down, left, right = ["7", "F", "|"], ["J", "L", "|"], ["F", "L", "-"], ["7", "J", "-"]
    up_bad, down_bad, left_bad, right_bad = ["J", "L", "-", "#"], ["7", "F", "-", "#"], ["7", "J", "|", "#"], ["F", "L", "|", "#"]
    directions = [-1j, 1j, -1, 1]
    neighbours = [grid.get(pos + d, "#") for d in directions]
    u, d, l, r = neighbours

    options = []

    if u not in up_bad and d not in down_bad and l not in left and r not in right:
        options.append('|')
    if l not in left_bad and r not in right_bad and u not in up and d not in down:
        options.append('-')
    if d not in down_bad and r not in right_bad and u not in up and l not in left:
        options.append('F')
    if d not in down_bad and l not in left_bad and u not in up and r not in right:
        options.append('7')
    if u not in up_bad and l not in left_bad and d not in down and r not in right:
        options.append('J')
    if u not in up_bad and r not in right_bad and d not in down and l not in left:
        options.append('L')
    return options

def score(grid):
    pipes = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    return sum(s * (1 + int(p.imag) + int(p.real) * 1000)
               for p, c in grid.items() if (s := pipes.get(c, 0)))


def prop(grid, dots):
    change = True
    while change:
        solved = set()
        change = False
        for dot in list(dots):
            options = check(grid,dot)
            if len(options) == 1:
                change = True
                grid[dot] = options[0]
                loop_length = loop(grid, dot)
                if 0 < loop_length < all_but_blocks:
                    return False
                solved.add(dot)
            elif len(options) == 0:
                return False
        dots.difference_update(solved)
    return True

loop_directions = { '|': (-1j, 1j), '-': (-1, 1), 'F': (1j, 1), '7': (-1, 1j), 'J': (-1j, -1), 'L': (-1j, 1) }
def loop(grid,start):
    d1, d2 = loop_directions[grid[start]]
    n1, n2 = start + d1, start + d2
    if grid.get(n1) not in loop_directions or grid.get(n2) not in loop_directions:
        return 0
    prev = start
    curr = n1
    steps = 1
    while True:
        if curr == start:
            return steps
        if grid.get(curr) not in loop_directions:
            return 0
        d1, d2 = loop_directions[grid[curr]]
        next_cell = curr + d1 if curr + d1 != prev else curr + d2
        prev, curr = curr, next_cell
        steps += 1


def pockets(dots):
    remaining = dots.copy()
    result = []

    while remaining:
        start = remaining.pop()
        pocket = {start}
        stack = [start]
        while stack:
            curr = stack.pop()
            for d in [-1j,1j,-1,1]:
                nb = curr + d
                if nb in remaining:
                    remaining.remove(nb)
                    pocket.add(nb)
                    stack.append(nb)
        result.append(pocket)
    return result




def solve(grid, dots):
    if prop(grid, dots) == False:
        return None
    if not dots:
        return grid


    smallest = min(pockets(dots), key=len)
    best_dot = min(smallest, key=lambda d: len(check(grid, d)))
    options = check(grid, best_dot)

    for option in options:
        new_grid = grid.copy()
        new_dots = dots.copy()
        new_grid[best_dot] = option
        new_dots.remove(best_dot)
        loop_length = loop(new_grid, best_dot)
        if 0 < loop_length < all_but_blocks:
            continue
        elif loop_length == all_but_blocks:
            return new_grid
        res = solve(new_grid, new_dots)
        if res is not None:
            return res
    return None


prop(grid,dots)
solution_1 = score(grid)

### SOLUTION 1
print("Part One : " + str(solution_1))

submit(solution_1, part="a", day=9, year=2026)



# PART 2
solution_2 = score(solve(grid,dots))

### SOLUTION 2
print("Part Two : " + str(solution_2))

submit(solution_2, part="b", day=9, year=2026)
