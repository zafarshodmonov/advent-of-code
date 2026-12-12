
import re


class Solution:

    def __init__(self):
        self.e = 0

    def hp1(self, a):
        if self.e == 0:
            self.e = a
            return
        self.e = self.e * 10 + a

    def hp2(self, a):
        self.e *= a

    def hp3(self, a):
        self.e //= a

    def hp4(self, a, b):
        if self.e == 0:
            if a == 0:
                self.e = b
            return

        x = 0
        i = 0

        while self.e:
            y = self.e % 10

            if y == a:
                x += b * pow(10, i)
            else:
                x += y * pow(10, i)

            self.e //= 10
            i += 1

        self.e = x

    def hp5(self):
        self.e = int(oct(self.e)[2:])

    def hp6(self):
        self.e //= 10


def parse_input(line):
    buttons = []

    for button in re.findall(r'\[.*?\]', line):
        button = button[1:-1]

        if button == "oct":
            buttons.append(("hp5", ()))

        elif button == "bksp":
            buttons.append(("hp6", ()))

        elif button.startswith("*"):
            buttons.append(("hp2", (int(button[1:]),)))

        elif button.startswith("/"):
            buttons.append(("hp3", (int(button[1:]),)))

        elif "->" in button:
            a, b = map(int, button.split("->"))
            buttons.append(("hp4", (a, b)))

        else:
            buttons.append(("hp1", (int(button),)))

    return buttons



def solve(line):
    buttons = parse_input(line)

    visited = set()
    stack = [0]
    total = 0

    while stack:
        current = stack.pop()

        if current in visited:
            continue

        visited.add(current)
        total += current

        for method, args in buttons:
            new_sol = Solution()
            new_sol.e = current

            getattr(new_sol, method)(*args)

            # Agar 4 xonadan oshsa, eski qiymat qoladi
            if new_sol.e > 9999:
                new_sol.e = current

            if new_sol.e not in visited:
                stack.append(new_sol.e)

    return total



def main():
    with open("input.txt", "r") as file:
        line = file.read().strip()

    print(solve(line))


if __name__ == "__main__":
    main()
