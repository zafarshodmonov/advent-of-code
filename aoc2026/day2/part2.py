
def solve(program):
    colors = "roygbv"

    # Har bir rang sonini hisoblaymiz
    counts = [program.count(c) for c in colors]

    current = 0  # Robot red nuqtasidan boshlaydi
    total = 0

    while sum(counts) > 0:

        # Eng katta masofadan eng kichigiga qarab tekshiramiz
        for distance in range(6, 0, -1):
            target = (current + distance) % 6

            if counts[target] > 0:
                total += distance
                counts[target] -= 1
                current = target
                break

    return total


def main():
    with open("input.txt", "r") as f:
        program = f.read().strip()

    print(solve(program))


if __name__ == "__main__":
    main()
