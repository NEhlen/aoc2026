import numpy as np
import os

test = False

if not test:
    with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
        data = f.read().strip().splitlines()
else:
    with open(os.path.join(os.path.dirname(__file__), "test.txt"), "r") as f:
        data = f.read().strip().splitlines()


data = np.array([list(line) for line in data])
data = (data == "#").astype(int)

# find squares of 1s in the data via convolution
from scipy.signal import convolve2d

total_squares = 0
for size in range(2, data.shape[0] + 1):
    kernel = np.zeros((size, size), dtype=int)
    kernel[0, 0] = 1
    kernel[0, -1] = 1
    kernel[-1, 0] = 1
    kernel[-1, -1] = 1
    squares = convolve2d(data, kernel, mode="valid") == 4

    total_squares += np.sum(squares)
    print(f"Squares of size {size}: {np.sum(squares)}")
print(f"Total squares: {total_squares}")


# part B
data_B = data.astype(bool)
H, W = data_B.shape

square_B = 0

for a in range(1, min(H, W)):
    for b in range(min(H, W) - a):

        s = a + b

        h = H - s
        w = W - s

        corner0 = data_B[b : b + h, :w]
        corner1 = data_B[s : s + h, b : b + w]
        corner2 = data_B[:h, a : a + w]
        corner3 = data_B[a : a + h, s : s + w]

        squares = corner0 & corner1 & corner2 & corner3

        square_B += np.count_nonzero(squares)

print(f"Total squares: {square_B}")
