
import re
from heapq import heappush, heappop

INF = float("inf")

DIRECTIONS = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1),
]


def parse_input(filename):
    with open(filename) as file:
        text = file.read()

    rooms = {}

    pattern = r'Room "(.)":\s*(.*?)(?=Room "|$)'

    for name, body in re.findall(pattern, text, re.S):
        lines = body.split()
        n = len(lines[0])

        rooms[name] = {
            "recursive": lines[:n],
            "mundane": lines[n:]
        }

    return rooms


def dijkstra(graph, start):
    distances = {start: 0}
    heap = [(0, start)]

    while heap:
        dist, node = heappop(heap)

        if dist != distances[node]:
            continue

        for neighbor, weight in graph[node]:
            new_dist = dist + weight

            if new_dist < distances.get(neighbor, INF):
                distances[neighbor] = new_dist

                heappush(
                    heap,
                    (new_dist, neighbor)
                )

    return distances


def compress_graph(graph, ports):
    compressed = {}

    for start in ports:
        distances = dijkstra(graph, start)

        connections = {
            end: distances[end]
            for end in ports
            if end != start and end in distances
        }

        if connections:
            compressed[start] = connections

    return compressed


def build_mundane(grid):
    n = len(grid)
    graph = {}

    for r in range(n):
        for c in range(n):

            if grid[r][c] == "#":
                continue

            graph[(r, c)] = []

            for dr, dc in DIRECTIONS:
                nr = r + dr
                nc = c + dc

                if (
                    0 <= nr < n
                    and 0 <= nc < n
                    and grid[nr][nc] == "."
                ):
                    graph[(r, c)].append(
                        ((nr, nc), 1)
                    )

    ports = [
        (r, c)
        for r, c in graph
        if r == 0
        or c == 0
        or r == n - 1
        or c == n - 1
    ]

    return compress_graph(graph, ports)


def build_recursive(grid, previous, size):
    n = len(grid)
    new_size = n * size

    graph = {}

    # 1. Kichik xonalarning graflarini joylashtirish
    for i, row in enumerate(grid):
        for j, name in enumerate(row):

            room_graph = previous[name]

            row_offset = i * size
            col_offset = j * size

            for (r, c), connections in room_graph.items():

                node = (
                    row_offset + r,
                    col_offset + c
                )

                graph[node] = [
                    (
                        (row_offset + nr, col_offset + nc),
                        weight
                    )
                    for (nr, nc), weight
                    in connections.items()
                ]

    # 2. Qo'shni xonalarning eshiklarini bog'lash
    for (r, c), edges in graph.items():

        for dr, dc in DIRECTIONS:
            nr = r + dr
            nc = c + dc

            different_room = (
                (r // size, c // size)
                !=
                (nr // size, nc // size)
            )

            if different_room and (nr, nc) in graph:
                edges.append(((nr, nc), 1))

    # 3. Faqat tashqi chegara nuqtalarini olish
    ports = [
        (r, c)
        for r, c in graph
        if r == 0
        or c == 0
        or r == new_size - 1
        or c == new_size - 1
    ]

    # 4. Katta grafni yana siqish
    return compress_graph(graph, ports)


def solve(filename, expansions=8):
    rooms = parse_input(filename)

    size = len(rooms["T"]["mundane"])

    # DP[0]: oddiy xonalar
    dp = {
        name: build_mundane(room["mundane"])
        for name, room in rooms.items()
    }

    # Boshlang'ich recursive T + 8 ta expansion
    for level in range(expansions + 1):

        dp = {
            name: build_recursive(
                room["recursive"],
                dp,
                size
            )
            for name, room in rooms.items()
        }

        size *= len(rooms["T"]["recursive"])

    # Yakuniy T xonasining siqilgan grafi
    final_graph = dp["T"]

    answer = min(
        (
            distance
            for (r, c), connections in final_graph.items()
            if c == 0
            for (nr, nc), distance in connections.items()
            if nc == size - 1
        ),
        default=INF
    )

    return answer


if __name__ == "__main__":
    print(solve("input.txt"))
