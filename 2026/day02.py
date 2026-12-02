import tools as t
import numpy as np
from collections import Counter
from itertools import pairwise

def load_data(filename) -> list[str]:
    data = t.load(filename)
    lines = data.splitlines()
    return lines

path = "roygbv"
reverse_path = path[0] + path[:0:-1]
path_length = len(path)
positions = {c: i for i, c in enumerate(path)}

def compute_distance(line: str) -> int:
    return sum(
        (positions[b] - positions[a]) % path_length or path_length
        for a, b in pairwise(path[0] + line)
    )

def part_01(filename: str) -> None:
    result = 0
    lines = load_data(filename)

    # For the samples, since there were several, I put one on each line.

    for line in lines:
        result = compute_distance(line)
        print("Total distance: ", result)
    print(f"Part 1: result = {result}")

def compute_longest_arrangement(line: str) -> int:
    counts = Counter(line)
    arrangement = "".join(c * counts[c] for c in reverse_path)
    return compute_distance(arrangement)

def part_02(filename: str) -> None:
    result = 0
    lines = load_data(filename)
    path_vals = {c:n for n,c in enumerate(path)}
    for line in lines:
        result = compute_longest_arrangement(line)
        print("Total distance: ", result)

    print(f"Part 2: result = {result}")


if __name__ == "__main__":
    part_01("day02s1.txt")
    part_01("day02.txt")

    print()
    part_02("day02s2.txt")
    part_02("day02.txt")

