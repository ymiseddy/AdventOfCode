import tools as t
import numpy as np
import re
import json
import math
from collections import deque

def load_data(filename) -> list[str]:
    data = t.load(filename)
    lines = data.splitlines()
    return lines

op_graph_connection = re.compile(r"(\d+)")

def build_connections(lines: list[str]) -> dict[int, list[int]]:
    connections = {}
    for line in lines:
        groups = re.findall(op_graph_connection, line)
        node = int(groups[0])
        connected_nodes = set([int(g.replace(",","")) for g in groups[1:] if g is not None])
        if node not in connections:
            connections[node] = set()
        connections[node].update(connected_nodes)

        for n in connected_nodes:
            if n not in connections:
                connections[n] = set()
            connections[n].add(node)
    return connections

def eccentricity(node, connections: dict[int, list[int]]) -> float:
    visited = set()
    queue = [(node, 0)]
    distances = {node: 0}

    while queue:
        current_node, distance = queue.pop(0)
        visited.add(current_node)

        for neighbor in connections.get(current_node, []):
            if neighbor not in visited:
                if neighbor not in distances or distance + 1 < distances[neighbor]:
                    distances[neighbor] = distance + 1
                    queue.append((neighbor, distance + 1))

    amax = max(distances.values()) if distances else 0
    return amax

def shortest_path(node1, node2, connections: dict[int, list[int]]) -> list[int]:
    visited = set()
    queue = [(node1, [node1])]

    while queue:
        current_node, path = queue.pop(0)
        print(len(queue), len(path))
        visited.add(current_node)

        if current_node == node2:
            return path

        for neighbor in connections.get(current_node, []):
            if neighbor not in visited:
                queue.append((neighbor, path + [neighbor]))

    return []



def part_01(filename: str) -> None:
    result = 0
    lines = load_data(filename)
    connections = build_connections(lines)

    eccentricities = {
        node: eccentricity(node, connections) for node in connections
    }

    result = min(eccentricities, key=eccentricities.get)
    print(f"Part 1: result = {result}")


def connections_to_spatial_grid(connections: dict[int, list[int]]) -> np.ndarray:
  n = len(connections)
  k = math.isqrt(n)
  if k * k != n:
    raise ValueError(f"Expected a square number of nodes, got {n}.")

  corners = [node for node, nbrs in connections.items() if len(nbrs) == 2]
  if not corners:
    raise ValueError("No corner node found.")

  start = corners[0]
  n0, n1 = connections[start]

  # Anchor start at (0, 0) and its two neighbors at (0, 1) and (1, 0)
  coords: dict[int, tuple[int, int]] = {
      start: (0, 0),
      n0: (0, 1),
      n1: (1, 0),
  }
  occupied: dict[tuple[int, int], int] = {pos: node for node, pos in coords.items()}

  directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
  queue = deque([start, n0, n1])

  while len(coords) < n and queue:
    curr = queue.popleft()
    r, c = coords[curr]

    for nxt in connections[curr]:
      if nxt in coords:
        continue

      # Candidate positions adjacent to curr that are inside bounds and free
      candidates = [
          (r + dr, c + dc)
          for dr, dc in directions
          if 0 <= r + dr < k and 0 <= c + dc < k and (r + dr, c + dc) not in occupied
      ]

      if len(candidates) == 1:
        pos = candidates[0]
        coords[nxt] = pos
        occupied[pos] = nxt
        queue.append(nxt)
      elif len(candidates) > 1:

        # Narrow down using neighbors of `nxt` that already have coordinates
        placed_nbr_positions = {
            coords[m] for m in connections[nxt] if m in coords
        }

        # Any valid position for `nxt` must be adjacent to every already-placed neighbor of `nxt`
        filtered = [
            pos
            for pos in candidates
            if all(
                abs(pos[0] - pr) + abs(pos[1] - pc) == 1
                for pr, pc in placed_nbr_positions
            )
        ]
        if len(filtered) == 1:
          pos = filtered[0]
          coords[nxt] = pos
          occupied[pos] = nxt
          queue.append(nxt)

  if len(coords) != n:
    raise ValueError(f"Could not place all {n} nodes (placed {len(coords)}).")

  grid = np.empty((k, k), dtype=int)
  for node, (r, c) in coords.items():
    grid[r, c] = node

  return grid


def part_02(filename: str) -> None:
    result = 0
    lines = load_data(filename)
    connections = build_connections(lines)

    max_idx = max(connections.keys())

    grid = connections_to_spatial_grid(connections)

    # After putting everything in a grid, we know that node 2 (29,59) 
    # will be at it's minimum x and maximum y coordinate, so we rotate
    # checking this condition until it is in the correct orientation.

    point = np.argwhere(grid == 2)[0]
    min_x = point[0]
    max_y = point[1]
    r = 0
    tmp_grid = grid
    for x in range(1,3):
        tmp_grid = np.rot90(grid, x)
        point = np.argwhere(tmp_grid == 2)[0]
        if point[0] < min_x and point[1] > max_y:
            r = x
    tmp_grid = np.rot90(grid, r)
    point = np.argwhere(tmp_grid == 2)[0]
    translate = np.array([29,59]) - point

    # Target point is 2026.
    tp = np.argwhere(tmp_grid == 2026)
    result = tp+translate

    print(f"Part 2: result = {result}")


if __name__ == "__main__":
    #part_01("day06s1.txt")
    #part_01("day06.txt")
    print()
    #part_02("day06s1.txt")
    part_02("day06.txt")

