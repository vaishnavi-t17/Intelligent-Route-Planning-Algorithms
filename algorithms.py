
"""Graph search algorithms for intelligent route planning."""

import heapq
import time
from collections import deque

import numpy as np


def get_neighbors(grid, position):
    """Return accessible neighbouring positions."""
    row, col = position
    rows, cols = grid.shape

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbors = []

    for dr, dc in directions:
        nr, nc = row + dr, col + dc

        if 0 <= nr < rows and 0 <= nc < cols:
            if grid[nr, nc] != 0:
                neighbors.append((nr, nc))

    return neighbors


def reconstruct_path(parents, current):
    """Reconstruct a route from its parent dictionary."""
    path = []

    while current is not None:
        path.append(current)
        current = parents[current]

    return path[::-1]


def calculate_path_cost(grid, path):
    """Calculate the accumulated movement cost."""
    if not path:
        return float("inf")

    return sum(int(grid[position]) for position in path[1:])


def manhattan_distance(position, goal):
    """Calculate the Manhattan distance between two positions."""
    return (
        abs(position[0] - goal[0])
        + abs(position[1] - goal[1])
    )


def bfs(grid, start, goal):
    """Find the shortest route based on movement count."""
    queue = deque([start])
    parents = {start: None}
    explored = 0

    while queue:
        current = queue.popleft()
        explored += 1

        if current == goal:
            return reconstruct_path(parents, current), explored

        for neighbor in get_neighbors(grid, current):
            if neighbor not in parents:
                parents[neighbor] = current
                queue.append(neighbor)

    return [], explored


def dijkstra(grid, start, goal):
    """Find the minimum-cost route using a priority queue."""
    priority_queue = [(0, start)]
    distances = {start: 0}
    parents = {start: None}
    explored = 0

    while priority_queue:
        current_cost, current = heapq.heappop(priority_queue)

        if current_cost > distances[current]:
            continue

        explored += 1

        if current == goal:
            return (
                reconstruct_path(parents, current),
                explored
            )

        for neighbor in get_neighbors(grid, current):
            new_cost = current_cost + int(grid[neighbor])

            if new_cost < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_cost
                parents[neighbor] = current

                heapq.heappush(
                    priority_queue, (new_cost, neighbor)
                )

    return [], explored


def astar(grid, start, goal):
    """Find the minimum-cost route using heuristic guidance."""
    priority_queue = [
        (manhattan_distance(start, goal), 0, start)
    ]

    distances = {start: 0}
    parents = {start: None}
    explored = 0

    while priority_queue:
        _, current_cost, current = heapq.heappop(priority_queue)

        if current_cost > distances[current]:
            continue

        explored += 1

        if current == goal:
            return (
                reconstruct_path(parents, current),
                explored
            )

        for neighbor in get_neighbors(grid, current):
            new_cost = current_cost + int(grid[neighbor])

            if new_cost < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_cost
                parents[neighbor] = current

                priority = (
                    new_cost
                    + manhattan_distance(neighbor, goal)
                )

                heapq.heappush(
                    priority_queue,
                    (priority, new_cost, neighbor)
                )

    return [], explored


def generate_environment(size, obstacle_density=0.20, seed=42):
    """Generate a reproducible weighted navigation environment."""
    if size < 2:
        raise ValueError("Grid size must be at least 2.")

    if not 0 <= obstacle_density <= 1:
        raise ValueError("Invalid obstacle density.")

    rng = np.random.default_rng(seed)

    grid = rng.choice(
        [1, 3],
        size=(size, size),
        p=[0.75, 0.25]
    )

    obstacle_mask = rng.random((size, size)) < obstacle_density
    grid[obstacle_mask] = 0

    return grid


def run_search(grid, start, goal, algorithm_name):
    """Execute a search algorithm and collect performance metrics."""
    algorithms = {
        "BFS": bfs,
        "Dijkstra": dijkstra,
        "A*": astar
    }

    for row, col in (start, goal):
        if not (0 <= row < grid.shape[0]
                and 0 <= col < grid.shape[1]):
            raise ValueError("Position is outside the grid.")

        if grid[row, col] == 0:
            raise ValueError("Position cannot be an obstacle.")

    algorithm = algorithms[algorithm_name]

    start_time = time.perf_counter()

    path, explored = algorithm(grid, start, goal)

    elapsed_time = (time.perf_counter() - start_time) * 1000

    return {
        "algorithm": algorithm_name,
        "path": path,
        "path_found": bool(path),
        "path_length": len(path) - 1 if path else None,
        "path_cost": calculate_path_cost(grid, path) if path else None,
        "explored_nodes": explored,
        "execution_time": elapsed_time
    }
