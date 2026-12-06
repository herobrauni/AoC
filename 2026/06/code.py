# Advent of Code Year 2026 Day 6 solution
# Author = brauni
# Date = 2026-12-06

import re
import os
import networkx
import itertools
from aocd import submit
from aocd.models import Puzzle
puzzle = Puzzle(year=2026, day=6)


# with open(os.getcwd() + "/2026/06/example.txt", 'r') as f:
with open(os.getcwd() + "/AoC_private/2026/06/input.txt", 'r') as f:
    input = f.read()
    input = input.split("\n")
    # input = []
    # for line in f.readlines():
    # input.append(int(line))
    # input = [int(line) for line in f.readlines()]
    # input = [line for line in f.readlines()]

print(input)

# PART 1
g = networkx.Graph()

for line in input:
    bla = line.split("-")
    blub = bla[1].split(",")
    print(bla[0], blub)
    for b in blub:
        g.add_edge(bla[0], b)

corners = [n for n, d in g.degree() if d == 2]

distances = {c: networkx.single_source_shortest_path_length(g, c) for c in corners}
middle = [n for n in g.nodes if len({distances[c][n] for c in corners}) == 1]

solution_1 = middle[0] if middle else 0

### SOLUTION 1
print("Part One : " + str(solution_1))

submit(solution_1, part="a", day=6, year=2026)



# PART 2
known = {
    '1': (47, 30),
    '2': (29, 59),
    '3': (56, 35),
}

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def search(g, x ,known):
    dists = {node: networkx.shortest_path_length(g, node, x) for node in known}

    x0, y0 = known['1']
    d0 = dists['1']

    candidates = []
    for x in range(x0 - d0, x0 + d0 + 1):
        for y in range(y0 - d0, y0 + d0 + 1):
            if all(manhattan((x, y), coord) == dists[node] for node, coord in known.items()):
                candidates.append((x, y))
    return candidates


candidates = search(g, "2026", known)

for corner in corners:
    c_cands = search(g, corner, known)
    d_to_corner = networkx.shortest_path_length(g, '2026', corner)
    candidates = [
        p for p in candidates
        if any(manhattan(p, c) == d_to_corner for c in c_cands)
    ]

### SOLUTION 2
print("Part Two : " + str(candidates[0]).replace("(", "").replace(")", "").replace(" ", ""))

submit(str(candidates[0]).replace("(", "").replace(")", "").replace(" ", ""), part="b", day=6, year=2026)
