import numpy as np
import os

test = False
if not test:
    grid_size = 41
    with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
        instructions = f.read().strip().splitlines()
else:
    grid_size = 3
    with open(os.path.join(os.path.dirname(__file__), "test.txt"), "r") as f:
        instructions = f.read().strip().splitlines()


# find number of lights:
lights = set()
for instruction in instructions:
    source, drains = instruction.split("-")
    lights.add(int(source))
    lights.update(map(int, drains.split(",")))

num_lights = len(lights)
id_to_idx = {light: i for i, light in enumerate(sorted(lights))}
idx_to_id = {i: light for light, i in id_to_idx.items()}

connectome = np.zeros((num_lights, num_lights), dtype=int)

for instruction in instructions:
    source, drains = instruction.split("-")
    source = id_to_idx[int(source)]
    drains = map(lambda x: id_to_idx[int(x)], drains.split(","))

    for drain in drains:
        connectome[source, drain] = 1
        connectome[drain, source] = 1
np.unique(connectome.sum(axis=1), return_counts=True)


# bfs from two adjacent corners
corners = np.where(connectome.sum(axis=1) == 2)[0]
corner0 = corners[0]


# bfs search with distance from start as grid array
def bfs(start, connectome):
    from collections import deque

    visited = set()
    queue = deque([(start, 0)])
    distances = {}
    while queue:
        node, dist = queue.popleft()
        if node in visited:
            continue
        visited.add(node)
        distances[node] = dist
        for neighbor in np.where(connectome[node] == 1)[0]:
            if neighbor not in visited:
                queue.append((neighbor, dist + 1))
    return distances


distances_from_corner0 = bfs(corner0, connectome)

corner1 = next(c for c in corners if distances_from_corner0[c] == grid_size - 1)

distances_from_corner1 = bfs(corner1, connectome)

potential_middle_from_corner_0 = [
    node for node, dist in distances_from_corner0.items() if dist == (grid_size - 1)
]
potential_middle_from_corner_1 = [
    node for node, dist in distances_from_corner1.items() if dist == (grid_size - 1)
]

potential_middle = set(potential_middle_from_corner_0) & set(
    potential_middle_from_corner_1
)
print([idx_to_id[idx] for idx in potential_middle])

# part B
# Reconstruct Cartesian coordinates
coordinates = {}

for idx in range(num_lights):
    d0 = distances_from_corner0[idx]
    d1 = distances_from_corner1[idx]

    x = (d0 - d1 + grid_size - 1) // 2
    y = (d0 + d1 - grid_size + 1) // 2

    coordinates[idx_to_id[idx]] = np.array([x, y])


# Known reference coordinates
if test:
    reference = {
        1: np.array([11, 20]),
        2: np.array([10, 22]),
        3: np.array([12, 20]),
    }
    target = 7
else:
    reference = {
        1: np.array([47, 30]),
        2: np.array([29, 59]),
        3: np.array([56, 35]),
    }
    target = 2026


# Enumerate all eight orientations
for swap in [False, True]:
    for sx in [-1, 1]:
        for sy in [-1, 1]:

            R = np.diag([sx, sy])

            if swap:
                R = R[:, ::-1]

            # Determine translation from light 1
            t = reference[1] - R @ coordinates[1]

            # Check remaining reference points
            if all(
                np.array_equal(R @ coordinates[i] + t, reference[i]) for i in [2, 3]
            ):
                result = R @ coordinates[target] + t
                print(f"{result[0]},{result[1]}")
