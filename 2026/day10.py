import tools as t
import math

def load_data(filename) -> list[str]:
    data = t.load(filename)
    lines = data.splitlines()
    return lines

def load_grids(filename) -> list[list[list[str]]]:
    data = t.load(filename)
    gridstr = data.split("\n\n")

    grids = []
    for grid in gridstr:
        grid = [list(g) for g in grid.splitlines()]
        grids.append(grid)
    return grids

def find_all(grid: list[list[str]], char: str) -> list[tuple[int, int]]:
    result = []
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c == char:
                result.append((x, y))
    return result

def bfs(grid: list[list[str]], start: tuple[int, int]) -> int:
    # Implement Dijkstra's algorithm to find the shortest path from start to end
    # This is a placeholder implementation; you will need to fill in the details

    queue = [(start, 0)]  # (position, distance)
    visited = set()
    while queue:
        position, distance = queue.pop(0)
        if position in visited:
            continue
        visited.add(position)

        x, y = position
        # Check adjacent positions (up, down, left, right)
        for dx, dy in t.cardinal_directions:
            new_x, new_y = x + dx, y + dy
            if 0 <= new_y < len(grid) and 0 <= new_x < len(grid[0]):
                if grid[new_y][new_x] != '#':
                    queue.append(((new_x, new_y), distance + 1))
                if grid[new_y][new_x] == 'S':
                    return distance + 1  # Found a shelter
    return 0

def print_grid(grid: list[list[str]]) -> None:
    for row in grid:
        print("".join(row))
    print()


def solve_robots(grid: list[list[str]]) -> int:
    robots = find_all(grid, "@")
    total_distance = 0
    for robot in robots:
        distance = bfs(grid, robot)
        total_distance += distance
    return total_distance

def part_01(filename: str) -> None:
    result = 0
    grids = load_grids(filename)

    found = []
    for grid in grids:
        print_grid(grid) 
        tt = solve_robots(grid)
        found.append(tt)
        print(tt)

    # product of all found
    result = math.prod(found)

    print(f"Part 1: result = {result}")

def part_02(filename: str) -> None:
    result = 0
    grid = load_grids(filename)
    print(f"Part 2: result = {result}")

if __name__ == "__main__":
    part_01("day10s1.txt")
    part_01("day10.txt")
    print()
    #part_02("day00s1.txt")
    #part_02("day00.txt")

