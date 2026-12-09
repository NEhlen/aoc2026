from collections import deque

import numpy as np
import os

test = False

if not test:
    with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
        input_ = f.read().strip().splitlines()
else:
    with open(os.path.join(os.path.dirname(__file__), "test.txt"), "r") as f:
        input_ = f.read().strip().splitlines()

grid = np.array([[l for l in line] for line in input_])

base_print_times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}
connection_dirs = {
    "|": ["up", "down"],
    "-": ["left", "right"],
    "F": ["down", "right"],
    "7": ["down", "left"],
    "L": ["up", "right"],
    "J": ["up", "left"],
    "#": [],
}


def fill_next(grid):
    for yy in range(grid.shape[0]):
        for xx in range(grid.shape[1]):
            # check all four directions if they are viable
            # for a cell at the corner only check the directions that are within the grid boundaries
            # for a cell at the edge only check the directions that are within the grid boundaries

            cell = grid[yy, xx]
            if cell != ".":
                continue
            up_viable = False
            down_viable = False
            left_viable = False
            right_viable = False

            up_must = False
            down_must = False
            left_must = False
            right_must = False

            if yy > 0:
                up_viable = ("down" in connection_dirs.get(grid[yy - 1, xx], [])) or (
                    grid[yy - 1, xx] == "."
                )
                up_must = "down" in connection_dirs.get(grid[yy - 1, xx], [])
            if yy < grid.shape[0] - 1:
                down_viable = ("up" in connection_dirs.get(grid[yy + 1, xx], [])) or (
                    grid[yy + 1, xx] == "."
                )
                down_must = "up" in connection_dirs.get(grid[yy + 1, xx], [])
            if xx > 0:
                left_viable = (
                    "right" in connection_dirs.get(grid[yy, xx - 1], [])
                ) or (grid[yy, xx - 1] == ".")
                left_must = "right" in connection_dirs.get(grid[yy, xx - 1], [])
            if xx < grid.shape[1] - 1:
                right_viable = (
                    "left" in connection_dirs.get(grid[yy, xx + 1], [])
                ) or (grid[yy, xx + 1] == ".")
                right_must = "left" in connection_dirs.get(grid[yy, xx + 1], [])

            if left_must and right_must:
                grid[yy, xx] = "-"
                continue
            if up_must and down_must:
                grid[yy, xx] = "|"
                continue
            if up_must and right_must:
                grid[yy, xx] = "L"
                continue
            if down_must and right_must:
                grid[yy, xx] = "F"
                continue
            if down_must and left_must:
                grid[yy, xx] = "7"
                continue
            if up_must and left_must:
                grid[yy, xx] = "J"
                continue

            if (up_viable and down_viable) and not (left_viable or right_viable):
                grid[yy, xx] = "|"
            elif (left_viable and right_viable) and not (up_viable or down_viable):
                grid[yy, xx] = "-"
            elif up_viable and right_viable and not (down_viable or left_viable):
                grid[yy, xx] = "L"
            elif down_viable and right_viable and not (up_viable or left_viable):
                grid[yy, xx] = "F"
            elif down_viable and left_viable and not (up_viable or right_viable):
                grid[yy, xx] = "7"
            elif up_viable and left_viable and not (down_viable or right_viable):
                grid[yy, xx] = "J"
            else:
                continue
    return grid


changed = True
while changed:
    previous = grid.copy()
    grid = fill_next(grid)
    changed = not np.array_equal(grid, previous)

result = sum(
    base_print_times.get(str(grid[y, x]), 0) * (1 + y + 1000 * x)
    for y, x in np.ndindex(grid.shape)
)

print("result A", result)

# PART B
directions = [
    (-1, 0, "up", "down"),
    (1, 0, "down", "up"),
    (0, -1, "left", "right"),
    (0, 1, "right", "left"),
]

tile_dirs = {tile: set(dirs) for tile, dirs in connection_dirs.items() if tile != "#"}

all_tiles = frozenset(tile_dirs)

# Which tiles have a connection in a given direction?
connects = {
    direction: frozenset(tile for tile, dirs in tile_dirs.items() if direction in dirs)
    for _, _, direction, _ in directions
}

cells = [(y, x) for y, x in np.ndindex(grid.shape) if grid[y, x] != "#"]

cell_set = set(cells)
neighbors = {}
initial = {}

for y, x in cells:
    p = (y, x)

    neighbors[p] = [
        ((y + dy, x + dx), d, opposite)
        for dy, dx, d, opposite in directions
        if (y + dy, x + dx) in cell_set
    ]

    allowed_dirs = {d for _, d, _ in neighbors[p]}

    tile = str(grid[p])
    candidates = all_tiles if tile == "." else frozenset([tile])

    initial[p] = frozenset(t for t in candidates if tile_dirs[t] <= allowed_dirs)


def propagate(domains, changed):
    queue = deque(changed)

    if any(not domains[p] for p in changed):
        return False

    while queue:
        p = queue.popleft()
        source = domains[p]

        for q, d, opposite in neighbors[p]:
            old = domains[q]

            # No possible tile connects in this direction
            if not (source & connects[d]):
                new = old - connects[opposite]

            # Every possible tile connects in this direction
            elif source <= connects[d]:
                new = old & connects[opposite]

            # Both connection states are still possible
            else:
                continue

            # Contradiction
            if not new:
                return False

            # Propagate the change
            if new != old:
                domains[q] = new
                queue.append(q)

    return True


def possibly_connected(domains):
    seen = {cells[0]}
    queue = deque(seen)

    while queue:
        p = queue.popleft()

        for q, d, _ in neighbors[p]:
            if q not in seen and domains[p] & connects[d]:
                seen.add(q)
                queue.append(q)

    return len(seen) == len(cells)


def solve_part2():
    stack = [(initial.copy(), cells)]

    while stack:
        domains, changed = stack.pop()

        # Local constraint propagation
        if not propagate(domains, changed):
            continue

        # Global constraint
        if not possibly_connected(domains):
            continue

        unresolved = [p for p in cells if len(domains[p]) > 1]

        # Everything has collapsed successfully
        if not unresolved:
            result = grid.copy()

            for p, candidates in domains.items():
                result[p] = next(iter(candidates))

            return result

        # Minimum entropy heuristic
        p = min(unresolved, key=lambda p: len(domains[p]))

        # Try every possible collapse
        for tile in sorted(domains[p], reverse=True):
            branch = domains.copy()
            branch[p] = frozenset([tile])

            stack.append((branch, [p]))

    return None


solution = solve_part2()

if solution is None:
    print("No solution found")
else:
    for row in solution:
        print("".join(row))

    result = sum(
        base_print_times.get(str(solution[y, x]), 0) * (1 + y + 1000 * x)
        for y, x in np.ndindex(solution.shape)
    )

    print("result B", result)
