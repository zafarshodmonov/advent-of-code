

from collections import deque
from math import isqrt


def bfs(graph, start):
    dist = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in dist:
                dist[neighbor] = dist[current] + 1
                queue.append(neighbor)

    return dist


def main():
    graph = {}

    # 1. Inputni o'qish
    with open("input.txt", "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            node, neighbors = line.split("-")
            node = int(node)
            neighbors = list(map(int, neighbors.split(",")))

            graph.setdefault(node, set())

            for neighbor in neighbors:
                graph[node].add(neighbor)
                graph.setdefault(neighbor, set()).add(node)

    # 2. Grid o'lchamini aniqlash
    n = isqrt(len(graph))
    assert n * n == len(graph)

    # 3. Burchaklarni topish
    corners = [
        node for node in graph
        if len(graph[node]) == 2
    ]

    assert len(corners) == 4

    # 4. Birinchi burchakdan BFS
    start = corners[0]
    dist1 = bfs(graph, start)

    # Ikkinchi, unga qo'shni burchakni topish
    end = next(
        node for node in corners
        if dist1[node] == n - 1
    )

    # 5. Ikkinchi burchakdan ham BFS
    dist2 = bfs(graph, end)

    # 6. Har bir tugunning nisbiy koordinatasini hisoblash
    coords = {}

    for node in graph:
        d1 = dist1[node]
        d2 = dist2[node]

        x = (d1 - d2 + n - 1) // 2
        y = d1 - x

        coords[node] = (x, y)

    # 7. ID 1, 2, 3 uchun haqiqiy koordinatalar
    known = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }

    # 8. Gridning aylanishi va akslanishini aniqlash
    def transform(u, v, swap, sx, sy):
        if swap:
            return sx * v, sy * u

        return sx * u, sy * v

    answer_transform = None

    for swap in (False, True):
        for sx in (-1, 1):
            for sy in (-1, 1):

                # ID 1 orqali siljishni aniqlaymiz
                u, v = coords[1]
                a, b = transform(u, v, swap, sx, sy)

                tx = known[1][0] - a
                ty = known[1][1] - b

                # ID 2 va 3 bilan tekshiramiz
                valid = True

                for node in (2, 3):
                    u, v = coords[node]
                    a, b = transform(u, v, swap, sx, sy)

                    actual = (a + tx, b + ty)

                    if actual != known[node]:
                        valid = False
                        break

                if valid:
                    answer_transform = (swap, sx, sy, tx, ty)
                    break

            if answer_transform:
                break

        if answer_transform:
            break

    assert answer_transform is not None, "Grid yo'nalishi topilmadi!"

    # 9. ID 2026 ning haqiqiy koordinatasini hisoblash
    swap, sx, sy, tx, ty = answer_transform

    u, v = coords[2026]
    a, b = transform(u, v, swap, sx, sy)

    x = a + tx
    y = b + ty

    print(f"{x},{y}")


if __name__ == "__main__":
    main()
