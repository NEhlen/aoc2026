import numpy as np
import os

with open(os.path.join(os.path.dirname(__file__), "input.txt")) as f:
    data = f.read()
data = np.array([int(x) for x in data.split()])

nums = set(data)
counts = [np.sum(data == num) for num in nums]

count_dict = dict(zip(nums, counts))


top_3 = np.array(sorted(count_dict.items(), key=lambda x: x[1], reverse=True)[:3])
bottom_3 = np.array(sorted(count_dict.items(), key=lambda x: x[1])[:3])

print("top3 mult", np.multiply.reduce(top_3[:, 0]))
print("bottom3 mult", np.multiply.reduce(bottom_3[:, 0]))
