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

def analyze_cell(grid: list[list[str]], x: int, y: int) -> tuple[set[int], set[int]]:
    can = set()
    must = set()

    # Must connect up?
    if y > 0:
        cc = grid[y-1][x]
        nchar = Box.lines_ascii.index(cc)
        if nchar == Box.ud or nchar == Box.ld or nchar == Box.rd:
            must.add(t.up)
            can.add(t.up)
        if nchar == Box.empty:
            can.add(t.up)

    # Must connect down?
    if y < len(grid) - 1:
        cc = grid[y+1][x]
        nchar = Box.lines_ascii.index(cc)
        if nchar == Box.ud or nchar == Box.lu or nchar == Box.ru:
            must.add(t.down)
            can.add(t.down)
        if nchar == Box.empty:
            can.add(t.down)

    # Must connect left?
    if x > 0:
        cc = grid[y][x-1]
        nchar = Box.lines_ascii.index(cc)
        if nchar == Box.lr or nchar == Box.ru or nchar == Box.rd:
            must.add(t.left)
            can.add(t.left)
        if nchar == Box.empty:
            can.add(t.left)

    # Must connect right?
    if x < len(grid[0]) - 1:
        cc = grid[y][x+1]
        nchar = Box.lines_ascii.index(cc)
        if nchar == Box.lr or nchar == Box.lu or nchar == Box.ld:
            must.add(t.right)
            can.add(t.right)
        if nchar == Box.empty:
            can.add(t.right)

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



def analyze_grid(grid: list[list[str]]) -> bool:
    changed = False
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            cell = grid[y][x]
            if cell != ".":
                continue
            can, must = analyze_cell(grid, x, y)
            if len(must) == 2:
                res = must
            else:
                res = can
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

        #print_grid(grid, x, y)
        #print(f"Following from {x}, {y} in direction {direction} found cell {cell}")
        #input()
        

        if direction == t.up:
            y -= 1
        elif direction == t.down:
            y += 1
        elif direction == t.left:
            x -= 1
        elif direction == t.right:
            x += 1
        length += 1

        cell = grid[y][x]
        if cell == "#":
            return ((x, y), length)
        if cell == ".":
            return ((x, y), length)
        direction = cell_new_direction(grid[y][x], direction)

    return ((-1, -1), length)

def direction_to(sx,sy, ex, ey) -> int:
    if sx == ex:
        if sy < ey:
            return t.down
        elif sy > ey:
            return t.up
    elif sy == ey:
        if sx < ex:
            return t.right
        elif sx > ex:
            return t.left
    raise ValueError(f"Invalid direction from {sx},{sy} to {ex},{ey}")

def analyze_grid_2(grid: list[list[str]]) -> bool:
    changed = False
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            cell = grid[y][x]
            if cell != ".":
                continue
            can, must = analyze_cell(grid, x, y)
            if len(must) == 2:
                res = must
            else:
                res = can
                for dir in must:
                    terminal, length = follow_from(grid, x, y, dir)
                    #print("Following from", x, y, "in direction", dir, "found terminal", terminal, "length", length)
                    # Check if terminal is adjacent to the current cell
                    distance = abs(terminal[0] - x) + abs(terminal[1] - y)

                    # If we end up in a cell that id adjacent to the current cell, then we cannot put a trace in that direction
                    # because it would create a loop.
                    if distance == 1:
                        d = direction_to(x, y, terminal[0], terminal[1])
                        if d in res:
                            res.remove(d)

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

def cost_grid(grid: list[list[str]]) -> int:
    total = 0
    for x in range(len(grid[0])):
        for y in range(len(grid)):
            cell = grid[y][x]
            if cell in costs:
                position_factor = 1 + 1000*x + y
                total += position_factor * costs[cell]
    return total

def fix_all_possible(grid: list[list[str]]):
    while True:
        changed = analyze_grid(grid)
        if not changed:
            break

def fix_all_possible_2(grid: list[list[str]]):
    while True:
        changed = analyze_grid_2(grid)
        if not changed:
            break

def part_01(filename: str) -> None:
    result = 0
    grid = load_grid(filename)
    print_grid(grid)

    print()
    round = 0
    fix_all_possible(grid)
    print_grid(grid)
    result = cost_grid(grid)
    print(f"Part 1: result = {result}")


def can_place(grid: list[list[str]], x: int, y: int) -> list[str]:
    cell = grid[y][x]
    if cell != ".":
        return []

    can, must = analyze_cell(grid, x, y)
    if len(can) == 0:
        return []
    possible = []
    if (t.up in can and t.down in can) and not (t.left in must or t.right in must):
        possible.append(Box.lines_ascii[Box.ud])
    if (t.left in can and t.right in can) and not (t.up in must or t.down in must):
        possible.append(Box.lines_ascii[Box.lr])
    if (t.up in can and t.right in can) and not (t.down in must or t.left in must):
        possible.append(Box.lines_ascii[Box.ru])
    if (t.up in can and t.left in can) and not (t.down in must or t.right in must):
        possible.append(Box.lines_ascii[Box.lu])
    if (t.down in can and t.right in can) and not (t.up in must or t.left in must):
        possible.append(Box.lines_ascii[Box.rd])
    if (t.down in can and t.left in can) and not (t.up in must or t.right in must):
        possible.append(Box.lines_ascii[Box.ld])

    return possible

def trace_fix(grid: list[list[str]], x: int, y: int) -> bool:
    if grid[y][x] == "#":
        raise ValueError(f"Starting point {x}, {y} is a wall")

    if grid[y][x] == ".":
        raise ValueError(f"Starting point {x}, {y} is empty")

    points_to_visit = sum(len(row) - row.count("#") for row in grid)

    nx, ny = x, y
    visited = []
    changed = []
    last_move = -1
    last_changed_char = "Z"
    needs_unwrap = False
    while True:
        def unwrap():
            nonlocal nx, ny, last_move, last_changed_char, needs_unwrap
            if len(changed) > 0:
                last_changed, last_changed_char, last_move = changed.pop()
                nx, ny = -1, -1
                z = (-1, -1)
                while z != last_changed:
                    z = visited.pop()
                nx, ny = z
                grid[ny][nx] = "."
                return True
            else:
                print("No more changes to unwrap")
                return False

        #print_grid(grid, nx, ny)
        #print("At", nx, ny, "cell", grid[ny][nx], "last_move", last_move)


        if needs_unwrap:
            if not unwrap():
                return False
            needs_unwrap = False
            #print("After unwrap, at", nx, ny, "cell", grid[ny][nx], "last_changed_char", last_changed_char, "last move", last_move)

        if (nx, ny) in visited:
            if len(visited) == points_to_visit:
                print("All points visited")
                return True
            #print("Triggering unwrap because we are at a visited point", nx, ny)
            needs_unwrap = True
            continue
        else:
            visited.append((nx, ny))

        cell = grid[ny][nx]
        if cell == ".":
            # What pieces can we place here?
            possible = can_place(grid, nx, ny)
            idx = 0
            #print(f"Possible pieces to place: {possible} Last changed char: {last_changed_char}")
            if last_changed_char in possible:
                idx = possible.index(last_changed_char) + 1
            if idx > len(possible) - 1:
                needs_unwrap = True
                #print("Triggering unwrap because no more possible pieces to place")
                continue
            cell = possible[idx]
            if (nx, ny) == (8, 2) and cell=="L":
                print_grid(grid)
                print("***** Placed", cell, "at", nx, ny, possible)
            grid[ny][nx] = cell
            last_changed_char = ""
            changed.append(((nx, ny), cell, last_move))
            #print(changed)
            ##rint("Changed cell", nx, ny, "to", grid[ny][nx])

        # Can we move up?
        if last_move != t.down and cell in (Box.lines_ascii[Box.ud], Box.lines_ascii[Box.lu], Box.lines_ascii[Box.ru]):
            last_move = t.up
            nx, ny = nx, ny - 1
        # Can we move right?
        elif last_move != t.left and cell in (Box.lines_ascii[Box.lr], Box.lines_ascii[Box.ru], Box.lines_ascii[Box.rd]):
            last_move = t.right
            nx, ny = nx + 1, ny
        # Can we move down?
        elif last_move != t.up and cell in (Box.lines_ascii[Box.ud], Box.lines_ascii[Box.ld], Box.lines_ascii[Box.rd]):
            last_move = t.down
            nx, ny = nx, ny + 1
        # Can we move left?
        elif last_move != t.right and cell in (Box.lines_ascii[Box.lr], Box.lines_ascii[Box.lu], Box.lines_ascii[Box.ld]):
            last_move = t.left
            nx, ny = nx - 1, ny



def part_02(filename: str) -> None:
    result = 0
    grid = load_grid(filename)
    print_grid(grid)

    print()
    round = 0
    fix_all_possible_2(grid)
    print_grid(grid)
    result = cost_grid(grid)
    print(f"Part 2: result = {result}")
    # result = 0
    # grid = load_grid(filename)
    # points = sum(len(row) - row.count("#") for row in grid)
    # missing = sum(row.count(".") for row in grid)
    # print(points, missing)
    # fix_all_possible(grid)
    # print_grid(grid)
    # points = sum(len(row) - row.count("#") for row in grid)
    # missing = sum(row.count(".") for row in grid)
    # print(points, missing)

    # sx, sy = 0, 0
    # while grid[sy][sx] == "#":
    #     print("Searching for starting point", sx, sy, "cell", grid[sy][sx])
    #     sx += 1
    #     if sx >= len(grid[0]):
    #         sx = 0
    #         sy += 1
    #         if sy >= len(grid):
    #             print("No starting point found")
    #             return
    # print("Starting point found at", sx, sy, "cell", grid[sy][sx])
    # val = trace_fix(grid, sx, sy)
    # if val:
    #     print("Successfully traced the grid")
    # result = cost_grid(grid)
    # print_grid(grid)
    # print(f"Part 2: result = {result}")

if __name__ == "__main__":
    #part_01("day09s1.txt")
    #part_01("day09s2.txt")
    #part_01("day09.txt")
    print()
    #part_02("day09s2.txt")
    part_02("day09.txt")
    
    #x, y = 1,2
    #terminal, length = follow_from(grid, x, y, t.up)
    #print(terminal)
    #distance = abs(terminal[0] - x) + abs(terminal[1] - y)

    #if distance == 1:
    #    print("found adjacent.")
    #    print(direction_to(x, y, terminal[0], terminal[1]))

