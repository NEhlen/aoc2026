import numpy as np
from numpy.typing import NDArray
import os

test = False

if not test:
    with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
        locations = f.read().strip().splitlines()
else:
    with open(os.path.join(os.path.dirname(__file__), "test.txt"), "r") as f:
        locations = f.read().strip().splitlines()


connections = dict(location.split(" is ") for location in locations)

cur = "SHOVEL"
from functools import cache


@cache
def evaluate(node: str) -> NDArray[np.int_]:
    conn = connections[node]

    if conn.startswith("at "):
        return np.array(conn.split("at ")[1].split(","), dtype=int)

    elif conn.startswith("between "):
        XX, YY = conn.split("between ")[1].split(" and ")
        return (evaluate(XX) + evaluate(YY)) // 2

    elif "from" in conn:
        displacement = np.array(conn.split("from ")[0].split(","), dtype=int)
        dependency = conn.split("from ")[1]
        return evaluate(dependency) + displacement

    raise ValueError(f"Unknown instruction: {conn}")


print(",".join(map(str, evaluate("X"))))

import re

# Find all location names, including those only on the RHS
names = sorted(set(re.findall(r"\b[A-Z]+\b", "\n".join(locations))))
idx = {name: i for i, name in enumerate(names)}

# A @ solution = b
A = np.zeros((len(locations), len(names)))
b = np.zeros((len(locations), 2))

for i, line in enumerate(locations):
    node, conn = line.split(" is ")

    if conn.startswith("at "):
        # A = coordinates
        A[i, idx[node]] = 1
        b[i] = np.array(conn.split("at ")[1].split(","), dtype=int)

    elif conn.startswith("between "):
        # 2A - B - C = 0
        XX, YY = conn.split("between ")[1].split(" and ")

        A[i, idx[node]] += 2
        A[i, idx[XX]] -= 1
        A[i, idx[YY]] -= 1

    elif "from" in conn:
        # A - B = displacement
        displacement, dependency = conn.split(" from ")

        A[i, idx[node]] += 1
        A[i, idx[dependency]] -= 1
        b[i] = np.array(displacement.split(","), dtype=int)

    else:
        raise ValueError(f"Unknown instruction: {line}")


# Solve both spatial dimensions simultaneously
solution, residuals, rank, s = np.linalg.lstsq(A, b, rcond=None)

# Check whether X is uniquely determined, even if A is rank-deficient
if rank < len(names):
    target = np.zeros(len(names))
    target[idx["X"]] = 1

    weights = np.linalg.lstsq(A.T, target, rcond=None)[0]

    assert np.allclose(A.T @ weights, target, atol=1e-8), "X is not uniquely determined"

# Extract coordinates
result = solution[idx["X"]]

print("Raw solution:", result)
print("Maximum residual:", np.max(np.abs(A @ solution - b)))

assert np.allclose(result, np.rint(result), atol=1e-6, rtol=0)

x, y = np.rint(result).astype(int)
print(f"{x},{y}")
