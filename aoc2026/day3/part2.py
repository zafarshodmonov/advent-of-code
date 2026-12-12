from itertools import combinations

def solve(grid):
    trees = {
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == '#'
    }

    total = 0

    for (r1, c1), (r2, c2) in combinations(trees, 2):
        dr = r2 - r1
        dc = c2 - c1

        # Vektorni ikki yo'nalishda 90° burish
        for rr, cc in [(-dc, dr), (dc, -dr)]:
            p3 = (r1 + rr, c1 + cc)
            p4 = (r2 + rr, c2 + cc)

            if p3 in trees and p4 in trees:
                total += 1

    return total // 4


with open("input.txt") as f:
    grid = [line.strip() for line in f if line.strip()]

print(solve(grid))