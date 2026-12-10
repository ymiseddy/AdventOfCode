import numpy as np

def load(name: str):
    with open(name, "r") as f:
        data = f.read()
    return data

def int_columns(data):
    lines = data.splitlines()
    # We want to split each line by spaces and convert to integers.
    columns = []
    for line in lines:
        nums = [int(x) for x in line.split()]
        for i, num in enumerate(nums):
            if len(columns) <= i:
                columns.append([])
            columns[i].append(num)
    # Convert to numpy arrays
    for i in range(len(columns)):
        columns[i] = np.array(columns[i])
    return np.array(columns)


cardinal_directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
cardinal_and_diagonal_directions = [(0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0), (-1, 1)]

up = 0
right = 1
down = 2
left = 3

cardinal_direction_int = {
        (0, -1): up,
        (1, 0): right,
        (0, 1): down,
        (-1, 0): left
}

direction_map = {
    up: "up",
    right: "right",
    down: "down",
    left: "left"
}



class Box:
    lines = ["┌", "─", "┐", "│", "└", "┘", ".", "#"]
    lines_ascii = ["F", "-", "7", "|", "L", "J", ".", "#"]

    rd = 0
    lr = 1
    ld = 2
    ud = 3
    ru = 4
    lu = 5

    line_map = {
            0: "ru",
            1: "lr",
            2: "ld",
            3: "ud",
            4: "rd",
            5: "lu",
            6: "empty",
            7: "block"
        }
    empty = 6
    block = 7



