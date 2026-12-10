import tools as t
from tools import Box

costs = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

def load_data(filename) -> list[str]:
    data = t.load(filename)
    lines = data.splitlines()
    return lines

def load_grid(filename) -> list[list[str]]:
    lines = load_data(filename)
    grid = [list(line) for line in lines]
    return grid

def analyze_cell(grid: list[list[str]], x: int, y: int, adjacent_trace=False) -> tuple[set[int], set[int]]:
    can = set()
    must = set()

    # connect up?
    if y > 0:
        cc = grid[y-1][x]
        nchar = Box.lines_ascii.index(cc)
        if nchar == Box.ud or nchar == Box.ld or nchar == Box.rd:
            must.add(t.up)
            can.add(t.up)
        if nchar == Box.empty:
            can.add(t.up)

    # connect down?
    if y < len(grid) - 1:
        cc = grid[y+1][x]
        nchar = Box.lines_ascii.index(cc)
        if nchar == Box.ud or nchar == Box.lu or nchar == Box.ru:
            must.add(t.down)
            can.add(t.down)
        if nchar == Box.empty:
            can.add(t.down)

    # connect left?
    if x > 0:
        cc = grid[y][x-1]
        nchar = Box.lines_ascii.index(cc)
        if nchar == Box.lr or nchar == Box.ru or nchar == Box.rd:
            must.add(t.left)
            can.add(t.left)
        if nchar == Box.empty:
            can.add(t.left)

    # connect right?
    if x < len(grid[0]) - 1:
        cc = grid[y][x+1]
        nchar = Box.lines_ascii.index(cc)
        if nchar == Box.lr or nchar == Box.lu or nchar == Box.ld:
            must.add(t.right)
            can.add(t.right)
        if nchar == Box.empty:
            can.add(t.right)

    if len(must) == 2:
        can = must
        return must, must

    if not adjacent_trace:
        return (can, must)


    for dir in must:
        terminal, length = follow_from(grid, x, y, dir)

        # Check if terminal is adjacent to the current cell
        distance = abs(terminal[0] - x) + abs(terminal[1] - y)

        # If we end up in a cell that id adjacent to the current cell, then we cannot put a trace in that direction
        # because it would create a loop.
        if distance != 1:
            continue

        d = direction_to(x, y, terminal[0], terminal[1])
        can.remove(d)

    return (can, must)



def print_grid(grid: list[list[str]], sx=-1, syy=-1) -> None:
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if x == sx and y == syy:
                print("☺", end="")
            else:
                idx = Box.lines_ascii.index(grid[y][x])
                print(Box.lines[idx], end="")
                #print(grid[y][x], end="")
        print()

def print_raw_grid(grid: list[list[str]]) -> None:
    for row in grid:
        for cell in row:
            print(cell, end="")
        print()

def analyze_grid(grid: list[list[str]], adjacent_trace=False) -> bool:
    changed = False
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            cell = grid[y][x]
            if cell != ".":
                continue
            res, must = analyze_cell(grid, x, y, adjacent_trace)

            if len(res) != 2:
                continue

            if t.up in res and t.down in res:
                if cell != Box.lines_ascii[Box.ud]:
                    grid[y][x] = Box.lines_ascii[Box.ud]
                    changed = True
            elif t.left in res and t.right in res:
                if cell != Box.lines_ascii[Box.lr]:
                    grid[y][x] = Box.lines_ascii[Box.lr]
                    changed = True
            elif t.up in res and t.right in res:
                if cell != Box.lines_ascii[Box.ru]:
                    grid[y][x] = Box.lines_ascii[Box.ru]
                    changed = True
            elif t.up in res and t.left in res:
                if cell != Box.lines_ascii[Box.lu]:
                    grid[y][x] = Box.lines_ascii[Box.lu]
                    changed = True
            elif t.down in res and t.right in res:
                if cell != Box.lines_ascii[Box.rd]:
                    grid[y][x] = Box.lines_ascii[Box.rd]
                    changed = True
            elif t.down in res and t.left in res:
                if cell != Box.lines_ascii[Box.ld]:
                    grid[y][x] = Box.lines_ascii[Box.ld]
                    changed = True
    return changed

def cell_new_direction(cell: str, direction: int) -> int:
    idx = Box.lines_ascii.index(cell)
    if idx == Box.ud:
        if direction == t.up:
            return t.up
        elif direction == t.down:
            return t.down
    elif idx == Box.lr:
        if direction == t.left:
            return t.left
        elif direction == t.right:
            return t.right
    elif idx == Box.ru:
        if direction == t.down:
            return t.right
        elif direction == t.left:
            return t.up
    elif idx == Box.lu:
        if direction == t.down:
            return t.left
        elif direction == t.right:
            return t.up
    elif idx == Box.rd:
        if direction == t.up:
            return t.right
        elif direction == t.left:
            return t.down
    elif idx == Box.ld:
        if direction == t.up:
            return t.left
        elif direction == t.right:
            return t.down

    raise ValueError(f"Invalid cell {cell} or direction {direction}")

def follow_from(grid: list[list[str]], x: int, y: int, direction: int) -> tuple[tuple[int, int], int]:
    length = 0
    cell = ""
    while True:
        if x < 0 or x >= len(grid[0]) or y < 0 or y >= len(grid):
            break

        cardinal_point = t.cardinal_directions[direction]
        x += cardinal_point[0]
        y += cardinal_point[1] 

        cell = grid[y][x]
        if cell == "#":
            return ((x, y), length)
        if cell == ".":
            return ((x, y), length)
        direction = cell_new_direction(grid[y][x], direction)

    return ((-1, -1), length)

def direction_to(sx,sy, ex, ey) -> int:
    delta = (ex - sx, ey - sy)
    if delta in t.cardinal_direction_int:
        return t.cardinal_direction_int[delta]
    raise ValueError(f"Invalid direction from {sx},{sy} to {ex},{ey}")


def cost_grid(grid: list[list[str]]) -> int:
    total = 0
    for x in range(len(grid[0])):
        for y in range(len(grid)):
            cell = grid[y][x]
            if cell in costs:
                position_factor = 1 + 1000*x + y
                total += position_factor * costs[cell]
    return total

def fix_all_possible(grid: list[list[str]], adjacent_trace=False):
    while True:
        changed = analyze_grid(grid, adjacent_trace)
        if not changed:
            break

def part_01(filename: str) -> None:
    grid = load_grid(filename)

    print()
    fix_all_possible(grid)
    result = cost_grid(grid)
    print(f"Part 1: result = {result}")


def part_02(filename: str) -> None:
    result = 0
    grid = load_grid(filename)
    fix_all_possible(grid, adjacent_trace=True)
    result = cost_grid(grid)
    print(f"Part 2: result = {result}")

if __name__ == "__main__":
    #part_01("day09s1.txt")
    #part_01("day09s2.txt")
    part_01("day09.txt")
    print()
    #part_02("day09s2.txt")
    part_02("day09.txt")

