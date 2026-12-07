import numpy as np
import os
from sympy import divisors

test = False

if not test:
    with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
        data = f.read().strip().splitlines()
else:
    with open(os.path.join(os.path.dirname(__file__), "testB.txt"), "r") as f:
        data = f.read().strip().splitlines()

barcodes = data.copy()


def get_pairwise_distance_divisors_set(barcode: str):
    colors = set((i, c) for i, c in enumerate(barcode) if c != "?")
    color_pair_distances = set()
    for col0 in colors:
        for col1 in colors:
            if col0 != col1:
                distance = abs(col0[0] - col1[0])
                if col0[1] == col1[1]:
                    continue
                color_pair_distances.add(distance)

    divisors_set = set()
    for d in color_pair_distances:
        divisors_set.update(divisors(d))
    return divisors_set


total_number_of_instructions = 0
for barcode in barcodes:
    forbidden = get_pairwise_distance_divisors_set(barcode)
    k = 1
    while k in forbidden:
        k += 1
    print("min loop", k)
    total_number_of_instructions += k
print("total number of instructions", total_number_of_instructions)


# part B

barcode_b = "".join(barcodes)

forbidden_set = get_pairwise_distance_divisors_set(barcode_b)
k = 1
while k in forbidden_set:
    k += 1
print("min loop for part B", k)
