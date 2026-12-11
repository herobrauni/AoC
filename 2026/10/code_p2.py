# Advent of Code Year 2026 Day 10 solution
# Author = brauni
# Date = 2026-12-10

import math
import networkx as nx
import heapq
from itertools import count
import os
from aocd import submit
from aocd.models import Puzzle
puzzle = Puzzle(year=2026, day=10)


# with open(os.getcwd() + "/2026/10/example.txt", 'r') as f:
with open(os.getcwd() + "/AoC_private/2026/10/input.txt", 'r') as f:
    input = f.read()
    input = input.split("\n\n")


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


def move(state, d, walkable):
    return tuple(p + d if p + d in walkable else p for p in state)

def astar(start, is_goal, neighbors, heuristic):
    tie = count()
    open_heap = [(heuristic(start), next(tie), 0, start)]
    best_g = {start: 0}

    while open_heap: 
        _, _, g, state = heapq.heappop(open_heap)

        if g > best_g.get(state, float("inf")):
            continue

        if is_goal(state):
            return g

        for next_state, cost in neighbors(state):
            new_g = g + cost
            if new_g < best_g.get(next_state, float("inf")):
                best_g[next_state] = new_g
                f = new_g + heuristic(next_state)
                heapq.heappush(open_heap, (f, next(tie), new_g, next_state))

    return None

def solve(grid):
    graph, starts, ends = to_graph(grid)

    lengths_from_end = {
        end: nx.single_source_shortest_path_length(graph, end) for end in ends
    }

    pairs = [
        (start, end)
        for start in starts
        for end in ends
        if start in lengths_from_end[end]
    ]
    assert len(pairs) == len(starts) == len(ends), f"ambiguous pairing: {pairs}"

    walkable = set(graph)
    start_state = tuple(start for start, end in pairs)
    goal_state = tuple(end for start, end in pairs)
    dists = [lengths_from_end[end] for start, end in pairs]

    def neighbors(state):
        for d in (1, -1, 1j, -1j):
            nxt = move(state, d, walkable)
            if nxt != state:
                yield nxt, 1

    def heuristic(state):
        return max(dist[p] for dist, p in zip(dists, state))

    print_grid(grid)
    print(f"\n{len(starts)} starts, {len(ends)} ends, {len(pairs)} pairs")

    steps = astar(
        start_state,
        lambda state: state == goal_state,
        neighbors,
        heuristic,
    )
    print("Steps:", steps)
    return steps


solution_2 = math.prod([solve(x) for x in grids])

### SOLUTION 2
print("Part Two : " + str(solution_2))

submit(solution_2, part="b", day=10, year=2026)
