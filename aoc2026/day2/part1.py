
def solve(program):
    colors = "roygbv"

    current = 0
    total = 0

    for color in program.strip():
        target = colors.index(color)

        distance = (target - current) % 6

        if distance == 0:
            distance = 6

        total += distance
        current = target

    return total


def main():
    with open("input.txt", "r") as f:
        program = f.read().strip()

    print(solve(program))


if __name__ == "__main__":
    main()
