def valid(barcode, k):
    seen = [-1] * k

    for i, char in enumerate(barcode):
        if char == "?":
            continue

        pos = i % k
        color = ord(char)

        if seen[pos] != -1 and seen[pos] != color:
            return False

        seen[pos] = color

    return True


with open("input.txt") as f:
    barcode = "".join(f.read().split())

for k in range(1, len(barcode) + 1):
    if valid(barcode, k):
        print(k)
        break