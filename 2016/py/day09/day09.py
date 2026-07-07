import re

example = """A(1x5)BC"""
example3 = """(6x1)(1x3)A"""
example4 = """X(8x2)(3x3)ABCY"""

with open('2016/py/day09/day09.txt') as f:
    lines = f.read()

data = example3
data = lines


res = ""
flag = -1
i = 0
while i < len(data):
    ch = data[i]
    if ch == "(":
        flag = i
    elif ch == ")":
        a,b = re.findall(r"\d+", data[flag+1:i])[:2]
        res += data[i+1:i+1+int(a)] * int(b)
        flag = -1
        i += int(a)
    elif flag == -1:
        res += ch
    
    i += 1

# print(res)
print(len(res))
        