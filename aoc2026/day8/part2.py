from math import isqrt


def get_char(seed, p):
    m = len(seed)

    while p >= m:
        d = p - m

        # Belgi qaysi qadamda qo'shilgan?
        n = (isqrt(8 * d + 1) - 1) // 2 + 1

        # Qo'shilgan qism ichidagi indeks
        offset = d - n * (n - 1) // 2

        # Belgining oldingi indeksi
        p = 2 * n - 2 - offset

    return seed[p]


def solve(seed, start, length):
    start -= 1

    return "".join(
        get_char(seed, p)
        for p in range(start, start + length)
    )


seed = "swbchgpd"
start = 1267 + 100_000_000_000_000
length = 16

print(solve(seed, start, length))