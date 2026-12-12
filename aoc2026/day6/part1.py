class Node:
    def __init__(self, v=0, n=None):
        self.v = v
        self.n = n if n is not None else []


class Solution:
    def __init__(self, begin_node, step):
        self.start = begin_node
        self.step = step

    def sv(self):
        x = self.start

        # Boshlang'ich burchakning ikki qo'shnisi
        first, sec = x.n

        for i in range(self.step):

            if i == 0:
                # Birinchi diagonal qadam
                common = set(first.n) & set(sec.n)
                common.discard(x)
                x = common.pop()

            else:
                # Oldingi qadamdan kirgan qo'shnilarni chiqaramiz
                outgoing = set(x.n) - {first, sec}
                a, b = outgoing

                # Keyingi diagonal tugunni topamiz
                common = set(a.n) & set(b.n)
                common.discard(x)

                x = common.pop()

                # Keyingi iteratsiya uchun qo'shnilarni yangilaymiz
                first, sec = a, b

        return x.v


def main():
    graph = {}

    # Input faylni o'qish
    with open("input.txt", "r") as f:
        for line in f:
            parts = line.strip().split("-")
            node = int(parts[0])
            neighbors = list(map(int, parts[1].split(",")))

            graph[node] = neighbors

    # Qo'shnilikni ikki tomonlama qilish
    for node, neighbors in list(graph.items()):
        for neighbor in neighbors:
            graph.setdefault(neighbor, [])
            if node not in graph[neighbor]:
                graph[neighbor].append(node)

    # Node obyektlarini yaratish
    nodes = {v: Node(v) for v in graph}

    for v, neighbors in graph.items():
        nodes[v].n = [nodes[x] for x in neighbors]

    # Burchak tugunini topish: uning degree qiymati 2
    corner = next(node for node in nodes.values() if len(node.n) == 2)

    # Grid o'lchami va diagonal qadamlar soni
    size = int(len(nodes) ** 0.5)
    step = size // 2

    solution = Solution(corner, step)
    print(solution.sv())


if __name__ == "__main__":
    main()