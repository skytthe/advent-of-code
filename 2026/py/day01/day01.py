
from typing import Counter
import numpy as np

example = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""".split()


with open('2026/py/day01/day01.txt') as f:
    lines = [line.strip() for line in f.readlines()]

data = example
data = lines

data = list(map(int,data))

c = Counter(data)

print(np.array(sorted(c.items(), reverse=True, key=lambda x : x[1])[:3])[:,0].prod())

print(np.array(sorted(c.items(), reverse=False, key=lambda x : x[1])[:3])[:,0].prod())
# print(np.array(sorted(c, reverse=False, key=c.get)[:3]).prod())



