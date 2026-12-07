import numpy as np
import os

test = True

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
    kernel = np.ones((size, size), dtype=int)
    squares = convolve2d(data, kernel, mode="valid") == size**2
    total_squares += np.sum(squares)
    print(f"Squares of size {size}: {np.sum(squares)}")
print(f"Total squares: {total_squares}")
