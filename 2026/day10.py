import tools as t
import math
import heapq
from collections import deque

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

    queue = deque()
    queue.append((start, 0))  # (position, distance)
    visited = set()
    while queue:
        position, distance = queue.pop()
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

def print_grid_with_robots(grid: list[list[str]], robots: tuple[tuple[int,int]]) -> None:
    for y, row in enumerate(grid):
        for x in range(len(row)):
            if (x, y) in robots:
                print("@", end="")
            else:
                if row[x] == "@":
                    print(".", end="")
                else:
                    print(row[x], end="")
        print()
    print()


def solve_robots(grid: list[list[str]]) -> int:
    robots = find_all(grid, "@")
    total_distance = 0
    for robot in robots:
        distance = bfs(grid, robot)
        total_distance += distance
    return total_distance

def build_dist(grid, shelters):
    dist = {s: 0 for s in shelters}
    q = deque(shelters)
    while q:
        x, y = q.popleft()
        for dx, dy in t.cardinal_directions:
            nx, ny = x + dx, y + dy
            if (0 <= ny < len(grid) and 0 <= nx < len(grid[0])
                    and grid[ny][nx] != '#' and (nx, ny) not in dist):
                dist[(nx, ny)] = dist[(x, y)] + 1
                q.append((nx, ny))
    return dist


def o_simultaneous_solve_robots(grid) -> int:
    robots = tuple(find_all(grid, "@"))
    shelters = set(find_all(grid, "S"))
    dist = build_dist(grid, shelters)

    h0 = h(robots, dist)
    if h0 == float('inf'):
        return -1  # unsolvable

    queue = [(h0, 0, robots)]
    best_g = {robots: 0}
    while queue:
        f, g, position = heapq.heappop(queue)
        if g > best_g.get(position, float('inf')):
            continue  # stale entry
        if all(r in shelters for r in position):
            return g

        for dx, dy in t.cardinal_directions:
            new_positions = []
            for x, y in position:
                nx, ny = x + dx, y + dy
                if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]) and grid[ny][nx] != '#':
                    new_positions.append((nx, ny))
                else:
                    new_positions.append((x, y))
            new_positions = tuple(new_positions)
            if new_positions == position:
                continue
            ng = g + 1
            if ng < best_g.get(new_positions, float('inf')):
                best_g[new_positions] = ng
                heapq.heappush(queue, (ng + h(new_positions, dist), ng, new_positions))
    return -1

def h(positions, dist) -> float:
    return max(dist.get(p, float('inf')) for p in positions)


def simultaneous_solve_robots(grid) -> int:
    robots = tuple(find_all(grid, "@"))
    shelters = set(find_all(grid, "S"))

    # Precompute distances from each cell to the nearest shelter
    distances = build_dist(grid, shelters)

    queue = [] 
    distance = h(robots, distances)
    heapq.heappush(queue, (distance, robots, 0))
    best_visited = {robots: 0}
    while queue:
        priority, position, old_distance = heapq.heappop(queue)

        # Check if all robots are in shelters
        if all(robot in shelters for robot in position):
            return old_distance

        # Check adjacent positions (up, down, left, right)
        for dx, dy in t.cardinal_directions:

            # Check if any of the robots can move in that direction
            new_positions = []
            for robot in position:
                new_x, new_y = robot[0] + dx, robot[1] + dy
                if 0 <= new_y < len(grid) and 0 <= new_x < len(grid[0]) \
                    and grid[new_y][new_x] != '#':
                        new_positions.append((new_x, new_y,))
                else:
                    new_positions.append(robot)  # Robot stays in place if it can't move

            new_positions = tuple(new_positions)
            if new_positions == position:
                continue  # No robot moved, skip this direction
            new_distance = old_distance + 1
            if best_visited.get(new_positions, float('inf')) <= new_distance:
                continue  # Skip if we have already found a better path to this position
            best_visited[new_positions] = new_distance
            heapq.heappush(queue, (new_distance + h(new_positions, distances), new_positions, new_distance))
    return 0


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
    grids = load_grids(filename)

    found = []
    for grid in grids:
        print_grid(grid) 
        tt = simultaneous_solve_robots(grid)
        found.append(tt)
        print(tt)

    # product of all found
    result = math.prod(found)
    
    print(f"Part 2: result = {result}")

if __name__ == "__main__":
    #part_01("day10s1.txt")
    #part_01("day10.txt")
    print()
    #part_02("day10s1.txt")
    part_02("day10.txt")

