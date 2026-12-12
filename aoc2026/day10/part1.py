from collections import deque
from math import prod


DIRECTIONS = [
    (-1, 0),  # UP
    (1, 0),   # DOWN
    (0, -1),  # LEFT
    (0, 1),   # RIGHT
]


def bfs(grid, start):
    rows = len(grid)
    cols = len(grid[0])

    r, c = start

    queue = deque([(r, c, 0)])
    visited = {start}

    while queue:
        r, c, distance = queue.popleft()

        # Boshpanaga yetib keldik
        if grid[r][c] == "S":
            return distance

        for dr, dc in DIRECTIONS:
            nr = r + dr
            nc = c + dc

            # Xarita chegarasini tekshirish
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue

            # Kristallardan o'tib bo'lmaydi
            if grid[nr][nc] == "#":
                continue

            # Oldin tekshirilgan katak
            if (nr, nc) in visited:
                continue

            visited.add((nr, nc))
            queue.append((nr, nc, distance + 1))

    raise ValueError("Shelter not found")


def solve_region(grid):
    robots = []

    # Barcha robotlarni topamiz
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "@":
                robots.append((r, c))

    # Har bir robot uchun minimal masofa
    distances = [
        bfs(grid, robot)
        for robot in robots
    ]

    return sum(distances)


def solve(filename):
    with open(filename) as file:
        text = file.read().strip()

    # Regionlar bo'sh qator bilan ajratilgan
    regions = [
        block.splitlines()
        for block in text.split("\n\n")
    ]

    results = []

    for i, grid in enumerate(regions, start=1):
        result = solve_region(grid)

        results.append(result)

        print(f"Region {i}: {result}")

    return prod(results)


answer = solve("input.txt")

print("Answer:", answer)