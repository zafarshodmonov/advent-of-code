from collections import deque

SHAPES = {
    "#": 0,
    "|": 5,
    "-": 10,
    "F": 6,
    "7": 12,
    "L": 3,
    "J": 9,
}

PRINT_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

DIRECTIONS = [
    (-1, 0),  # UP
    (0, 1),   # RIGHT
    (1, 0),   # DOWN
    (0, -1),  # LEFT
]


def solve(grid):
    rows = len(grid)
    cols = len(grid[0])

    possible = set(SHAPES.values()) - {0}

    # Har bir katakning mumkin bo'lgan shakllari
    domains = [
        [
            possible.copy() if ch == "."
            else {SHAPES[ch]}
            for ch in row
        ]
        for row in grid
    ]

    queue = deque(
        (r, c)
        for r in range(rows)
        for c in range(cols)
    )

    while queue:
        r, c = queue.popleft()

        old = domains[r][c]
        new = old.copy()

        # To'rtta qo'shnini tekshiramiz
        for i, (dr, dc) in enumerate(DIRECTIONS):
            nr, nc = r + dr, c + dc

            direction = 1 << i
            opposite = 1 << ((i + 2) % 4)

            if 0 <= nr < rows and 0 <= nc < cols:
                neighbor = domains[nr][nc]
            else:
                neighbor = {0}

            # Qo'shnining ulanish imkoniyatlari
            allowed = {
                bool(shape & opposite)
                for shape in neighbor
            }

            # Mos kelmaydigan shakllarni olib tashlaymiz
            new = {
                shape
                for shape in new
                if bool(shape & direction) in allowed
            }

        if not new:
            raise ValueError(f"Invalid tile: {r}, {c}")

        # Shakllar o'zgargan bo'lsa
        if new != old:
            domains[r][c] = new

            # Qo'shnilarni qayta tekshirish
            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    queue.append((nr, nc))

    # Bitmaskni belgiga qaytarish
    reverse = {
        value: key
        for key, value in SHAPES.items()
    }

    total = 0

    for r in range(rows):
        for c in range(cols):

            # Faqat aniq shakllarni hisoblaymiz
            if len(domains[r][c]) == 1:
                mask = next(iter(domains[r][c]))
                ch = reverse[mask]

                factor = 1 + r + 1000 * c

                total += PRINT_TIMES.get(ch, 0) * factor

    return total


with open("input.txt") as file:
    grid = [
        line.strip()
        for line in file
        if line.strip()
    ]

print(solve(grid))