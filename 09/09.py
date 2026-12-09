import numpy as np
import os

test = True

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
