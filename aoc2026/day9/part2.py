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

COSTS = {
    0: 0,
    5: 2,
    10: 3,
    6: 5,
    12: 7,
    3: 11,
    9: 13,
}

DIRECTIONS = [
    (-1, 0, 1, 4),  # UP
    (0, 1, 2, 8),   # RIGHT
    (1, 0, 4, 1),   # DOWN
    (0, -1, 8, 2),  # LEFT
]


class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]

        return x

    def union(self, a, b):
        a = self.find(a)
        b = self.find(b)

        if a == b:
            return False

        if self.size[a] < self.size[b]:
            a, b = b, a

        self.parent[b] = a
        self.size[a] += self.size[b]

        return True


def solve(grid):
    rows = len(grid)
    cols = len(grid[0])
    n = rows * cols

    possible = set(SHAPES.values()) - {0}

    # Har bir katakning mumkin bo'lgan shakllari
    domains = [
        possible.copy() if ch == "." else {SHAPES[ch]}
        for row in grid
        for ch in row
    ]

    # Qo'shnilar ro'yxati
    adj = [[] for _ in range(n)]

    for r in range(rows):
        for c in range(cols):
            u = r * cols + c

            for dr, dc, bit, opposite in DIRECTIONS:
                nr, nc = r + dr, c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    v = nr * cols + nc
                else:
                    v = -1

                adj[u].append((v, bit, opposite))

    # To'siq bo'lmagan kataklar
    active = [
        u for u in range(n)
        if domains[u] != {0}
    ]

    total_cells = len(active)

    # Constraint Propagation
    def propagate(queue):
        while queue:
            u = queue.popleft()

            old = domains[u]
            new = old.copy()

            for v, bit, opposite in adj[u]:

                if v == -1:
                    allowed = {False}
                else:
                    allowed = {
                        bool(shape & opposite)
                        for shape in domains[v]
                    }

                new = {
                    shape for shape in new
                    if bool(shape & bit) in allowed
                }

            if not new:
                raise ValueError("Invalid circuit")

            if new != old:
                domains[u] = new

                for v, _, _ in adj[u]:
                    if v != -1:
                        queue.append(v)

    # Chop etish vaqtini hisoblash
    def calculate():
        total = 0

        for u, domain in enumerate(domains):
            if len(domain) != 1:
                continue

            shape = next(iter(domain))
            r, c = divmod(u, cols)

            factor = 1 + r + 1000 * c

            total += COSTS[shape] * factor

        return total

    # Part One
    propagate(deque(range(n)))

    part_one = calculate()

    # Part Two
    while True:
        dsu = DSU(n)

        # 1. Majburiy ulanishlarni birlashtirish
        for u in active:
            for v, bit, opposite in adj[u]:

                if v <= u:
                    continue

                if all(shape & bit for shape in domains[u]):

                    if not dsu.union(u, v):
                        root = dsu.find(u)

                        if dsu.size[root] != total_cells:
                            raise ValueError("Small closed loop")

        queue = deque()

        # 2. Kichik halqa hosil qiluvchi
        #    ulanishlarni taqiqlash
        for u in active:
            for v, bit, opposite in adj[u]:

                if v <= u:
                    continue

                can_connect = any(
                    shape & bit for shape in domains[u]
                )

                must_connect = all(
                    shape & bit for shape in domains[u]
                )

                if not can_connect or must_connect:
                    continue

                root_u = dsu.find(u)
                root_v = dsu.find(v)

                if (
                    root_u == root_v
                    and dsu.size[root_u] < total_cells
                ):
                    domains[u] = {
                        shape for shape in domains[u]
                        if not shape & bit
                    }

                    domains[v] = {
                        shape for shape in domains[v]
                        if not shape & opposite
                    }

                    queue.extend([u, v])

                    for x in (u, v):
                        for neighbor, _, _ in adj[x]:
                            if neighbor != -1:
                                queue.append(neighbor)

        # 3. Yangi cheklov qolmagan bo'lsa
        if not queue:
            break

        # 4. Yangi cheklovlarni tarqatish
        propagate(queue)

    # Barcha shakllar aniqlanganini tekshirish
    assert all(len(d) == 1 for d in domains)

    # Barcha elektr yo'llari bitta komponentda
    assert len({dsu.find(u) for u in active}) == 1

    part_two = calculate()

    return part_one, part_two


with open("input.txt") as file:
    grid = [
        line.strip()
        for line in file
        if line.strip()
    ]

part_one, part_two = solve(grid)

print("Part One:", part_one)
print("Part Two:", part_two)