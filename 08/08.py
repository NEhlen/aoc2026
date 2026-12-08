import numpy as np
import os

test = False

if not test:
    with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
        input_ = f.read().strip().splitlines()
else:
    with open(os.path.join(os.path.dirname(__file__), "test.txt"), "r") as f:
        input_ = f.read().strip().splitlines()

input_ = dict(line.split(": ") for line in input_)

seed = input_["Seed"]
pw_start = int(input_["Password start"]) - 1
pw_length = int(input_["Password length"])

string_length = pw_start + pw_length

pw = seed
pos = 0
while len(pw) < string_length:
    addition = pw[pos : (2 * pos + 1)]
    pw += addition[::-1]
    pos += 1
    print(pw)
print(pw[pw_start : pw_start + pw_length])


# part B

pw_start += 100000000000000


def Ln(step):
    return len(seed) + step * (step + 1) // 2


# find out which step generates which indices
def get_step(i):
    from math import isqrt

    step = (1 + isqrt(1 + 8 * (i - len(seed)))) // 2
    return step


# get index one step before
def get_original_index(i):
    if i < len(seed):
        return i
    step = get_step(i)
    r = i - Ln(step - 1)
    ip = 2 * step - 2 - r
    return get_original_index(ip)


password = "".join(
    seed[get_original_index(i)] for i in range(pw_start, pw_start + pw_length)
)

print(password)
