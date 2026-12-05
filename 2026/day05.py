import tools as t
import numpy as np
import re
from itertools import product,chain

def load_data(filename) -> list[str]:
    data = t.load(filename)
    lines = data.splitlines()
    return lines


op_mul = re.compile(r"\*(\d)")
op_div = re.compile(r"/(\d)")
op_replace = re.compile(r"(\d)\-\>(\d)")

def extract_buttons(line: str) -> list[str]:
    buttons = re.findall(r"\[(.*?)\]", line)
    return buttons

def compute(buttons: list[str], display: str="0") -> int:

    for button in buttons:

        if len(button) == 1:
            if display == "0":
                display = button
            else:
                display += button

        m = op_div.match(button)
        if m:
            # Extract the literal
            literal = int(m.group(1))
            display = str(int(display) // literal)
            continue

        m = op_mul.match(button)
        if m:
            # Extract the literal
            literal = int(m.group(1))
            display = str(int(display) * literal)
            continue

        m = op_replace.match(button)
        if m:
            # Extract the literals
            old, new = int(m.group(1)), int(m.group(2))
            display = display.replace(str(old), str(new))
            continue

        if button == "oct":
            # Convert display to octal and back to decimal
            int_val = oct(int(display))[2:]
            display = str(int_val)
        if button == "bksp":
            # Remove last character from display
            display = display[:-1] if len(display) > 1 else "0"
    
    # Convert display to integer and return
    result = int(display) if display else 0
    return result


def part_01s(filename: str) -> None:
    result = 0
    lines = load_data(filename)
    for line in lines:
        buttons = extract_buttons(line)
        result = compute(buttons)
        print(f"result = {result}")
    print(f"Part 1: result = {result}")

def part_01(filename: str) -> None:
    result = 0
    line = load_data(filename)[0]
    buttons = extract_buttons(line)
    
    perms = chain.from_iterable(product(buttons, repeat=r) for r in range(1, 4))
    found = set()
    for perm in perms:
        computed = compute(list(perm))
        if computed in found:
            continue
        found.add(computed)
        if computed == 0:
            continue
        result += computed
    print(f"Part 1: result = {result}")


def bfs_compute(buttons: list[str], display: str) -> int:
    result = 0
    found = set()
    to_visit = [display]

    while to_visit:
        current_display = to_visit.pop(0)
        for button in buttons:
            new_display = compute([button], current_display)
            if (len(str(new_display)) > 4): 
                continue
            if new_display not in found:
                found.add(new_display)
                to_visit.append(str(new_display))
                result += int(new_display)

    return result


def part_02(filename: str) -> None:
    result = 0
    line = load_data(filename)[0]
    buttons = extract_buttons(line)
    result = bfs_compute(buttons, "0")

    print(f"Part 2: result = {result}")


if __name__ == "__main__":
    #part_01s("day05s1.txt")
    part_01("day05s2.txt")
    part_01("day05.txt")
    print()
    part_02("day05s2.txt")
    part_02("day05.txt")

