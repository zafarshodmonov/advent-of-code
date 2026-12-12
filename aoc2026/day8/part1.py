def solve(seed, start, length):
    n = 1

    while len(seed) < start + length - 1:
        seed += seed[n - 1 : 2 * n - 1][::-1]
        n += 1

    return seed[start - 1 : start - 1 + length]


with open("input.txt") as file:
    data = dict(
        line.strip().split(": ", 1)
        for line in file
        if line.strip()
    )

seed = data["Seed"]
start = int(data["Password start"])
length = int(data["Password length"])

print(solve(seed, start, length))