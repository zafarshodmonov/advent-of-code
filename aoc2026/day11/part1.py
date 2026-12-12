def solve(filename, acc=2026):
    with open(filename) as file:
        for line in file:
            parts = line.split()

            if not parts:
                continue

            # Shart mavjudligini tekshirish
            if len(parts) > 5:
                operator = parts[7]
                y = int(parts[8])

                if operator == "<" and acc >= y:
                    continue

                if operator == ">" and acc <= y:
                    continue

            # Qo'shish amali
            if parts[2] == "acc":
                acc += int(parts[4])

            # Ayirish amali
            else:
                acc = int(parts[2]) - acc

    return acc


print(solve("input.txt"))