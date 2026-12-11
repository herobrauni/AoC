# Advent of Code Year 2026 Day 10 solution
# Author = brauni
# Date = 2026-12-10

import re
from itertools import product
import networkx as nx
import os
from aocd import submit
from aocd.models import Puzzle
puzzle = Puzzle(year=2026, day=10)


# with open(os.getcwd() + "/2026/10/example.txt", 'r') as f:
with open(os.getcwd() + "/AoC_private/2026/10/input.txt", 'r') as f:
    input = f.read()
    input = input.split("\n\n")
    # input = []
    # for line in f.readlines():
    # input.append(int(line))
    # input = [int(line) for line in f.readlines()]
    # input = [line for line in f.readlines()]



def parse_grid(block):
    return {
        complex(x, y): char
        for y, line in enumerate(block.splitlines())
        for x, char in enumerate(line)
    }


def print_grid(grid):
    width = max(int(p.real) for p in grid) + 1
    height = max(int(p.imag) for p in grid) + 1
    for y in range(height):
        print("".join(str(grid.get(complex(x, y), " ")) for x in range(width)))


def to_graph(grid):
    graph = nx.Graph()
    starts, ends = [], []
    for pos, char in grid.items():
        if char == "#":
            continue
        graph.add_node(pos)
        if char == "@":
            starts.append(pos)
        elif char == "S":
            ends.append(pos)
    for pos in graph:
        for d in (1, -1, 1j, -1j):
            if pos + d in graph:
                graph.add_edge(pos, pos + d)
    return graph, starts, ends


grids = [parse_grid(block) for block in input if block.strip()]
graphs, starts, ends = [], [], []
for grid in grids:
    graph, grid_starts, grid_ends = to_graph(grid)
    graphs.append(graph)
    starts.append(grid_starts)
    ends.append(grid_ends)

for grid in grids:
    print_grid(grid)
    print()

reachable = []
for i, graph in enumerate(graphs):
    paths = {start: [] for start in starts[i]}
    for start, end in product(starts[i], ends[i]):
        if nx.has_path(graph, start, end):
            paths[start].append(end)
    reachable.append(paths)

for i, paths in enumerate(reachable):
    print(f"region {i}: {len(starts[i])} starts, {len(ends[i])} ends")
    for start, ends_reached in paths.items():
        print(f"  {start} -> {len(ends_reached)} end(s): {ends_reached}")
    print()


# PART 1
solution_1 = 1

for i, paths in enumerate(reachable):
    total = sum(
        nx.shortest_path_length(graphs[i], start, end)
        for start, ends_reached in paths.items()
        for end in ends_reached
    )
    print(f"region {i}: {total}")
    solution_1 *= total



### SOLUTION 1
print("Part One : " + str(solution_1))

submit(solution_1, part="a", day=10, year=2026)



# PART 2
solution_2 = 0



### SOLUTION 2
print("Part Two : " + str(solution_2))

# submit(solution_2, part="b", day=10, year=2026)
