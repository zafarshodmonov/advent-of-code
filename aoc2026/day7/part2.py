
import re
import numpy as np


def solve(data):
    instructions = []
    names = set()

    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue

        m = re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", line)
        if m:
            a, x, y = m.groups()
            instructions.append(("at", a, int(x), int(y)))
            names.add(a)
            continue

        m = re.fullmatch(
            r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)",
            line
        )
        if m:
            a, dx, dy, b = m.groups()
            instructions.append(("from", a, int(dx), int(dy), b))
            names.update([a, b])
            continue

        m = re.fullmatch(
            r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)",
            line
        )
        if m:
            a, b, c = m.groups()
            instructions.append(("between", a, b, c))
            names.update([a, b, c])

    names = sorted(names)
    index = {name: i for i, name in enumerate(names)}

    n = len(names)
    A = np.zeros((len(instructions), n))
    bx = np.zeros(len(instructions))
    by = np.zeros(len(instructions))

    for r, ins in enumerate(instructions):
        if ins[0] == "at":
            _, a, x, y = ins
            A[r, index[a]] = 1
            bx[r] = x
            by[r] = y

        elif ins[0] == "from":
            _, a, dx, dy, b = ins
            A[r, index[a]] = 1
            A[r, index[b]] -= 1
            bx[r] = dx
            by[r] = dy

        else:
            _, a, b, c = ins
            A[r, index[a]] = 2
            A[r, index[b]] -= 1
            A[r, index[c]] -= 1

    x = np.linalg.lstsq(A, bx, rcond=None)[0]
    y = np.linalg.lstsq(A, by, rcond=None)[0]

    i = index["X"]
    return round(x[i]), round(y[i])


with open("input.txt") as f:
    data = f.read()

print(solve(data))
