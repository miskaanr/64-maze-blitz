#!/usr/bin/env python3
"""64-Maze Blitz: fastest Python solver.

Reads a batch of mazes and writes the shortest path length (or -1) per maze.

File mode (grading): reads the single /input/<id>.in file and writes
/output/<id>.out.  Stream mode (sample check): reads stdin, writes stdout.

Bidirectional breadth-first search over a flat grid padded with walls,
layer by layer, integer cell indices only -- no (row, col) pairs, no dicts,
no sets.  Each step expands the smaller frontier, so open grids and long
corridors are searched from both ends and meet in the middle.
"""
import os
import sys
from collections import deque

WALL = 35  # ord('#')


def solve_maze(rows, R, C):
    """Shortest steps from S to E in one maze, or -1."""
    W = C + 2
    n = (R + 2) * W
    grid = bytearray(b'#' * n)
    start = -1
    goal = -1
    for r in range(R):
        row = rows[r]
        base = (r + 1) * W + 1
        grid[base:base + C] = row
        s = row.find(b'S')
        if s >= 0:
            start = base + s
        e = row.find(b'E')
        if e >= 0:
            goal = base + e
    if start < 0 or goal < 0:
        return -1

    ds = [-1] * n
    dt = [-1] * n
    ds[start] = 0
    dt[goal] = 0
    qs = deque([start])
    qt = deque([goal])
    ls = 0
    lt = 0
    while qs and qt:
        if len(qs) <= len(qt):
            # Expand one layer from the start side.
            ls += 1
            for _ in range(len(qs)):
                u = qs.popleft()
                v = u - W
                if grid[v] != WALL:
                    if dt[v] >= 0:
                        return ls + dt[v]
                    if ds[v] < 0:
                        ds[v] = ls
                        qs.append(v)
                v = u + W
                if grid[v] != WALL:
                    if dt[v] >= 0:
                        return ls + dt[v]
                    if ds[v] < 0:
                        ds[v] = ls
                        qs.append(v)
                v = u - 1
                if grid[v] != WALL:
                    if dt[v] >= 0:
                        return ls + dt[v]
                    if ds[v] < 0:
                        ds[v] = ls
                        qs.append(v)
                v = u + 1
                if grid[v] != WALL:
                    if dt[v] >= 0:
                        return ls + dt[v]
                    if ds[v] < 0:
                        ds[v] = ls
                        qs.append(v)
        else:
            # Expand one layer from the goal side.
            lt += 1
            for _ in range(len(qt)):
                u = qt.popleft()
                v = u - W
                if grid[v] != WALL:
                    if ds[v] >= 0:
                        return lt + ds[v]
                    if dt[v] < 0:
                        dt[v] = lt
                        qt.append(v)
                v = u + W
                if grid[v] != WALL:
                    if ds[v] >= 0:
                        return lt + ds[v]
                    if dt[v] < 0:
                        dt[v] = lt
                        qt.append(v)
                v = u - 1
                if grid[v] != WALL:
                    if ds[v] >= 0:
                        return lt + ds[v]
                    if dt[v] < 0:
                        dt[v] = lt
                        qt.append(v)
                v = u + 1
                if grid[v] != WALL:
                    if ds[v] >= 0:
                        return lt + ds[v]
                    if dt[v] < 0:
                        dt[v] = lt
                        qt.append(v)
    return -1


def solve_all(data):
    lines = data.split(b'\n')
    idx = 0
    # Skip any leading empty lines (tolerated; the grader sends none).
    while idx < len(lines) and not lines[idx]:
        idx += 1
    t = int(lines[idx])
    idx += 1
    out = []
    for _ in range(t):
        while idx < len(lines) and not lines[idx]:
            idx += 1
        r, c = lines[idx].split()
        R = int(r)
        C = int(c)
        idx += 1
        rows = lines[idx:idx + R]
        idx += R
        out.append(str(solve_maze(rows, R, C)))
    return '\n'.join(out) + '\n'


def main():
    in_dir = '/input'
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith('.in')]
        if names:
            name = sorted(names)[0]
            with open(os.path.join(in_dir, name), 'rb') as f:
                data = f.read()
            result = solve_all(data)
            out_dir = '/output'
            os.makedirs(out_dir, exist_ok=True)
            out_name = name[:-3] + '.out'
            with open(os.path.join(out_dir, out_name), 'wb') as f:
                f.write(result.encode())
            return
    data = sys.stdin.buffer.read()
    sys.stdout.write(solve_all(data))


if __name__ == '__main__':
    main()
