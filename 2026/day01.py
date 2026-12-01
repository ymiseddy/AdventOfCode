import tools as t
import numpy as np

def load_data(filename) -> np.ndarray:
    data = t.load(filename)
    lines = np.array(data.splitlines()).astype(np.int32)
    return lines

def part_01(filename: str) -> None:
    result = 0
    data = load_data(filename)
    bins = np.bincount(data)
    top3 = np.argsort(bins)[::-1][:3]
    result = np.prod(top3)
    print(f"Part 1: result = {result}")

def part_02(filename: str) -> None:
    result = 0
    data = load_data(filename)
    vals, counts = np.unique(data, return_counts=True)
    bottom3 = vals[np.argsort(counts)[:3]]
    result = np.prod(bottom3)
    print(f"Part 2: result = {result}")


if __name__ == "__main__":
    part_01("day01s1.txt")
    part_01("day01p1.txt")

    print()
    part_02("day01s1.txt")
    part_02("day01p1.txt")

#    part_02("day0s1.txt")
#    part_02("day0.txt")


