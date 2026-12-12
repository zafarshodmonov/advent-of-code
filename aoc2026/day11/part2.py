def merge_intervals(intervals):
    merged = []

    for left, right in sorted(intervals):
        if left > right:
            continue

        if merged and left <= merged[-1][1] + 1:
            merged[-1] = (
                merged[-1][0],
                max(merged[-1][1], right)
            )
        else:
            merged.append((left, right))

    return merged


def solve(filename, target=2026):
    with open(filename) as file:
        instructions = [
            line.split()
            for line in file
            if line.strip()
        ]

    # Yakuniy qiymatdan boshlaymiz
    intervals = [(target, target)]

    # Buyruqlarni teskari tartibda bajaramiz
    for parts in reversed(instructions):
        new_intervals = []

        is_add = parts[2] == "acc"

        x = int(parts[4] if is_add else parts[2])

        for left, right in intervals:

            # Arifmetik amalni teskari bajarish
            if is_add:
                lo = left - x
                hi = right - x
            else:
                lo = x - right
                hi = x - left

            # Shartsiz buyruq
            if len(parts) == 5:
                new_intervals.append((lo, hi))
                continue

            operator = parts[7]
            y = int(parts[8])

            if operator == "<":

                # Buyruq bajarilgan: acc < y
                new_intervals.append(
                    (lo, min(hi, y - 1))
                )

                # Buyruq bajarilmagan: acc >= y
                new_intervals.append(
                    (max(left, y), right)
                )

            else:

                # Buyruq bajarilgan: acc > y
                new_intervals.append(
                    (max(lo, y + 1), hi)
                )

                # Buyruq bajarilmagan: acc <= y
                new_intervals.append(
                    (left, min(right, y))
                )

        # Intervallarni birlashtirish
        intervals = merge_intervals(new_intervals)

    # Barcha mumkin bo'lgan location ID lar soni
    return sum(
        right - left + 1
        for left, right in intervals
    )


print(solve("input.txt"))