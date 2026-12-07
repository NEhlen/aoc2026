import numpy as np
import os
from math import floor

test = False
if not test:
    with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
        button_ops = f.read().strip()
else:
    with open(os.path.join(os.path.dirname(__file__), "test.txt"), "r") as f:
        button_ops = f.read().strip()


def integer_div(param: int, x: int) -> int:
    return floor(x / param)


def mul(param: int, x: int) -> int:
    return x * param


def replace(params: tuple[int, int], x: int) -> int:
    old, new = params
    string = str(x)
    return int(string.replace(str(old), str(new)))


def append(param: int, x: int) -> int:
    if x == 0:
        return param
    return x * 10 + param


def octet(x: int):
    return int(oct(x)[2:])


def backspace(x: int) -> int:
    return integer_div(10, x)


buttons = []
for but in button_ops.split():
    but = but.strip()[1:-1]
    if "->" in but:
        old, new = map(int, but.split("->"))
        buttons.append(lambda x, old=old, new=new: replace((old, new), x))
    elif but.startswith("*"):
        param = int(but[1:])
        buttons.append(lambda x, param=param: mul(param, x))
    elif but.startswith("/"):
        param = int(but[1:])
        buttons.append(lambda x, param=param: integer_div(param, x))
    elif "oct" in but:
        buttons.append(lambda x: octet(x))
    elif "bksp" in but:
        buttons.append(lambda x: backspace(x))
    else:
        param = int(but)
        buttons.append(lambda x, param=param: append(param, x))


# bfs
max_presses = 3
visited = {0}
frontier = {0}

for _ in range(max_presses):
    frontier = {button(x) for x in frontier for button in buttons} - visited

    visited.update(frontier)

    if not frontier:
        break

result = sum(visited)
print(result)


# part B

visited = {0}
frontier = {0}

while frontier:
    frontier = {
        y for x in frontier for button in buttons if (y := button(x)) < 10_000
    } - visited

    visited.update(frontier)

print(sum(visited))
