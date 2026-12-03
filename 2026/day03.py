import tools as t
import numpy as np
from itertools import combinations
from collections import defaultdict

def load_data(filename) -> list[list[str]]:
    data = t.load(filename)
    problems = data.split("\n\n");
    grids = [l.splitlines() for l in problems]

    return grids

def extract_tree_coords(grid: list[str]) -> list[tuple[int, int]]:
    tree_coords = []
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "#":
                tree_coords.append((x, y))

    return tree_coords

def count_squares_vertical(grid: list[str]) -> int:
    # This assumes the squares are vertical
    count = 0
    tree_coords = extract_tree_coords(grid)

    by_y = defaultdict(list)
    for x, y in tree_coords:
        by_y[y].append((x, y))

    for group in by_y.values():
        for c1, c2 in combinations(group, 2):
            d = abs(c1[0] - c2[0])
            c3 = (c1[0], c1[1] + d)
            c4 = (c2[0], c2[1] + d)

            if c3 in tree_coords and c4 in tree_coords:
                count += 1

    return count


def count_squares_any(grid: list[str]) -> int:
    """
    This function counts the number of squares that can be formed by the trees in the grid.
    It does this by checking the sides of the squares formed by the trees and ensuring that 
    the other two corners of the square are also trees.
    """
    trees = set(extract_tree_coords(grid))
    count = 0

    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx = x2 - x1
        dy = y2 - y1

        # Both differences must have the same parity.
        if (dx + dy) % 2:
            continue

        sx = x1 + x2
        sy = y1 + y2

        c3 = ((sx - dy) // 2, (sy + dx) // 2)
        c4 = ((sx + dy) // 2, (sy - dx) // 2)

        if c3 in trees and c4 in trees:
            count += 1

    return count // 2

def part_01(filename: str) -> None:
    result = 0
    load_data(filename)
    grids = load_data(filename)
    for grid in grids:
        result = count_squares_vertical(grid)
        print(f"result = {result}")

    print(f"Part 1: result = {result}")

def part_02(filename: str) -> None:
    result = 0
    load_data(filename)

    grids = load_data(filename)
    for grid in grids:
        result = count_squares_any(grid)
        print(f"result = {result}")

    print(f"Part 2: result = {result}")


if __name__ == "__main__":
    part_01("day03s1.txt")
    part_01("day03.txt")

    print()
    part_02("day03s2.txt")
    part_02("day03.txt")

