import tools as t
import numpy as np
from collections import Counter

def load_data(filename) -> list[str]:
    data = t.load(filename)
    lines = data.splitlines()
    return lines

path = "roygbv"

def compute_distance(line: str) -> int:
    p = 0
    for c in line:
        while True:
            p += 1
            mp = p % len(path)
            if path[mp] == c:
                break
    return p


def part_01(filename: str) -> None:
    result = 0
    lines = load_data(filename)
    for line in lines:
        result = compute_distance(line)
        print("Total distance: ", result)
    print(f"Part 1: result = {result}")

def part_02(filename: str) -> None:
    result = 0
    lines = load_data(filename)
    path = "roygbv"
    path_length = len(path)
    path_vals = {c:n for n,c in enumerate(path)}
    for line in lines:
        p = 0
        counts = dict(Counter(line))
        new_path = []
        while (not all(v == 0 for v in counts.values())):
            mp = p % len(path)
            for x in range(path_length):
                cc = path[(mp - x) % path_length]
                if counts.get(cc, 0) > 0:
                    new_path.append(cc)
                    counts[cc] -= 1
                    break
            else:
                raise ValueError("No valid character found in path")
        new_path = "".join(new_path)
        result = compute_distance(new_path)
        print("Total distance: ", result)

    print(f"Part 2: result = {result}")


if __name__ == "__main__":
    part_01("day02s1.txt")
    part_01("day02.txt")

    print()
    part_02("day02s2.txt")
    part_02("day02.txt")

