from collections import deque
from heapq import heappush, heappop
from math import prod
from array import array


DIRECTIONS = [
    (-1, 0),  # UP
    (1, 0),   # DOWN
    (0, -1),  # LEFT
    (0, 1),   # RIGHT
]


def build_robot(grid, cells, start):
    positions = [start]
    ids = {start: 0}

    # Robotning labirintidagi barcha kataklar
    for r, c in positions:
        for dr, dc in DIRECTIONS:
            p = (r + dr, c + dc)

            if p in cells and p not in ids:
                ids[p] = len(positions)
                positions.append(p)

    goals = [
        i for i, (r, c) in enumerate(positions)
        if grid[r][c] == "S"
    ]

    assert len(goals) == 1

    assert sum(
        grid[r][c] == "@"
        for r, c in positions
    ) == 1

    goal = goals[0]

    # Har bir katakdan to'rtta yo'nalishga o'tish
    transitions = [
        tuple(
            ids.get((r + dr, c + dc), i)
            for dr, dc in DIRECTIONS
        )
        for i, (r, c) in enumerate(positions)
    ]

    # Teskari o'tishlar
    reverse = [
        [[] for _ in range(4)]
        for _ in positions
    ]

    for u, moves in enumerate(transitions):
        for direction, v in enumerate(moves):
            reverse[v][direction].append(u)

    return transitions, reverse, goal


def pair_distances(a, b, goal_a, goal_b):
    """
    Ikkita robot uchun Reverse BFS.
    """

    m = len(b)

    distances = array("i", [-1]) * (len(a) * m)

    goal = goal_a * m + goal_b

    distances[goal] = 0
    queue = deque([goal])

    while queue:
        state = queue.popleft()

        u, v = divmod(state, m)

        distance = distances[state] + 1

        for direction in range(4):

            # Ikkala robotning oldingi pozitsiyalari
            for x in a[u][direction]:
                for y in b[v][direction]:

                    previous = x * m + y

                    if distances[previous] != -1:
                        continue

                    distances[previous] = distance
                    queue.append(previous)

    return distances


def solve_region(grid):
    cells = {
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch != "#"
    }

    starts = sorted(
        (r, c)
        for r, c in cells
        if grid[r][c] == "@"
    )

    transitions = []
    reverses = []
    goals = []

    # Har bir robot uchun transition table
    for start in starts:
        t, reverse, goal = build_robot(
            grid, cells, start
        )

        transitions.append(t)
        reverses.append(reverse)
        goals.append(goal)

    n = len(starts)

    # Barcha robot juftliklari uchun
    # minimal masofalarni hisoblash
    pairs = []

    for i in range(n):
        for j in range(i):

            distances = pair_distances(
                reverses[i],
                reverses[j],
                goals[i],
                goals[j],
            )

            pairs.append((
                i,
                j,
                len(transitions[j]),
                distances,
            ))

    # A* heuristic
    def heuristic(state):
        result = 0

        for i, j, m, distances in pairs:

            index = state[i] * m + state[j]
            distance = distances[index]

            if distance == -1:
                return float("inf")

            result = max(result, distance)

        return result

    # Har bir robotning boshlang'ich ID si 0
    initial = (0,) * n

    target = tuple(goals)

    best = {initial: 0}

    heap = [
        (heuristic(initial), 0, initial)
    ]

    # A* Search
    while heap:
        _, negative_g, state = heappop(heap)

        g = -negative_g

        if best[state] != g:
            continue

        # Barcha robotlar boshpanada
        if state == target:
            return g

        # Bitta buyruq barcha robotlarga
        for direction in range(4):

            new_state = tuple(
                t[position][direction]
                for t, position in zip(
                    transitions, state
                )
            )

            new_g = g + 1

            if new_g >= best.get(
                new_state, float("inf")
            ):
                continue

            h = heuristic(new_state)

            if h == float("inf"):
                continue

            best[new_state] = new_g

            heappush(
                heap,
                (
                    new_g + h,
                    -new_g,
                    new_state,
                ),
            )

    raise ValueError("Solution not found")


def solve(filename):
    with open(filename) as file:
        text = file.read().strip()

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


print("Answer:", solve("input.txt"))