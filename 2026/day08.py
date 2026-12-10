import tools as t
from math import isqrt, ceil

def load_data(filename) -> list[str]:
    data = t.load(filename)
    lines = data.splitlines()
    return lines


def get_char_at_index(seed: str | list[str], idx: int) -> str:
    l = len(seed)
    while idx >= l:
        k = idx - l + 1                       # 1-based position past the seed
        n = (isqrt(8 * k - 7) + 1) // 2       # block number: smallest n with n(n+1)/2 >= k
        idx = (n - 1) + n * (n + 1) // 2 - k  # source position, earlier in the string
    return seed[idx]

def part_01(filename: str) -> None:
    result = 0
    lines = load_data(filename)
    seed = list(lines[0].split(":")[1].strip())
    start = int(lines[1].split(":")[1].strip())
    length = int(lines[2].split(":")[1].strip())

    password = []
    for i in range(start-1, start+length-1):
        password.append(get_char_at_index(seed, i))

    result = "".join(password)
    print(f"Part 1: result = {result}")

def part_02(filename: str) -> None:
    result = 0
    lines = load_data(filename)
    seed = list(lines[0].split(":")[1].strip())
    start = int(lines[1].split(":")[1].strip())
    length = int(lines[2].split(":")[1].strip())

    start += 100000000000000
    password = []
    for i in range(start-1, start+length-1):
        password.append(get_char_at_index(seed, i))
    result = "".join(password)
    print(f"Part 2: result = {result}")

if __name__ == "__main__":
    part_01("day08s1.txt")
    part_01("day08.txt")
    print()
    part_02("day08s1.txt")
    part_02("day08.txt")

