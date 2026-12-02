from collections import Counter
from itertools import cycle

example = """roygbv"""

with open('2026/py/day02/day02.txt') as f:
    lines = f.read()

data = example
data = lines

c = Counter(data)

idx = 1
for ch in cycle("oygbvr"):
    if data[0] == ch:
        data = data[1:]
    if data == "":
        break
    idx += 1

print(idx)


new = "".join(ch*c[ch] for ch in "rvbgyo")

idx = 1
for ch in cycle("oygbvr"):
    if new[0] == ch:
        new = new[1:]
    if new == "":
        break
    idx += 1

print(idx)