
import re


def solve(data):
    locations = {}
    instructions = []

    # 1. Ko'rsatmalarni tahlil qilish
    for line in data.splitlines():
        line = line.strip()

        if not line:
            continue

        # A is at 123,456
        m = re.fullmatch(
            r"([A-Z]+) is at ([+-]?\d+),([+-]?\d+)",
            line
        )

        if m:
            name, x, y = m.groups()
            locations[name] = (int(x), int(y))
            continue

        # B is +17,-161 from A
        m = re.fullmatch(
            r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)",
            line
        )

        if m:
            name, dx, dy, parent = m.groups()

            instructions.append(
                ("from", name, int(dx), int(dy), parent)
            )
            continue

        # C is between A and B
        m = re.fullmatch(
            r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)",
            line
        )

        if m:
            name, a, b = m.groups()

            instructions.append(
                ("between", name, a, b)
            )

    # 2. Noma'lum koordinatalarni topish
    while "SHOVEL" not in locations:
        progress = False

        for instruction in instructions:
            kind = instruction[0]
            name = instruction[1]

            # Bu nuqta oldin topilgan bo'lsa, o'tkazib yuboramiz
            if name in locations:
                continue

            if kind == "from":
                _, name, dx, dy, parent = instruction

                if parent in locations:
                    x, y = locations[parent]

                    locations[name] = (
                        x + dx,
                        y + dy
                    )

                    progress = True

            elif kind == "between":
                _, name, a, b = instruction

                if a in locations and b in locations:
                    ax, ay = locations[a]
                    bx, by = locations[b]

                    locations[name] = (
                        (ax + bx) // 2,
                        (ay + by) // 2
                    )

                    progress = True

        # Hech qanday yangi koordinata topilmasa
        if not progress:
            raise ValueError(
                "SHOVEL koordinatasini aniqlab bo'lmadi"
            )

    return locations["SHOVEL"]


# Input faylni o'qish
with open("input.txt") as f:
    data = f.read()

print(solve(data))
