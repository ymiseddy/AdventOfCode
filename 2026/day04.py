import tools as t
import numpy as np
from itertools import combinations
from collections import defaultdict

def load_data(filename) -> list[str]:
    data = t.load(filename)
    return data.splitlines()

instructions = "roygbv"

def find_minimum_repeated(s: str) -> int:

    for i in range(len(s) - 1):
        pattern = s[:i+1]
        for i in range(len(s)):
            p = i % len(pattern)

            if s[i] != pattern[p] and s[i] != "?":
                if pattern[p] == "?":
                    pattern = pattern[:p] + s[i] + pattern[p+1:]
                    continue
                print("nomatch", pattern, pattern[p], s[i])
                break
        else:
            return len(pattern)

    return len(s)

def part_01(filename: str) -> None:
    result = 0
    lines = load_data(filename)
    for line in lines:
        count = find_minimum_repeated(line)
        result += count
        print(line, count)
    print(f"Part 1: result = {result}")

def part_02(filename: str) -> None:
    result = 0
    lines = load_data(filename)
    barcode = "".join(lines)
    result = find_minimum_repeated(barcode)
    print(f"Part 2: result = {result}")


if __name__ == "__main__":
    part_01("day04s1.txt")
    part_01("day04.txt")

    print()
    part_02("day04s2.txt")
    part_02("day04.txt")

