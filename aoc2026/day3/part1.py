def solve(grid):
    n = len(grid)

    trees = {
        (r, c)
        for r in range(n)
        for c in range(n)
        if grid[r][c] == '#'
    }

    total = 0

    for r, c in trees:
        max_d = min(n - 1 - r, n - 1 - c)

        for d in range(1, max_d + 1):
            if (
                (r, c + d) in trees and
                (r + d, c) in trees and
                (r + d, c + d) in trees
            ):
                total += 1

    return total


with open("input.txt") as f:
    grid = [line.strip() for line in f if line.strip()]

print(solve(grid))