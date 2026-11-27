#!/usr/bin/env python3
"""Independent finite checks supporting the proof of the OEIS A297444 conjecture.

The mathematical proof in A297444_report.md is universal; this script checks the
recurrence, digit patterns, down-variation values, dynamic-programming capacity
formulas, and minimality over the finite ranges printed at runtime.
"""


def digits3(n: int) -> list[int]:
    assert n > 0
    out = []
    while n:
        out.append(n % 3)
        n //= 3
    return out[::-1]


def value3(ds: list[int]) -> int:
    v = 0
    for d in ds:
        v = 3 * v + d
    return v


def down_variation(n: int) -> int:
    ds = digits3(n)
    return sum(max(a - b, 0) for a, b in zip(ds, ds[1:]))


def recurrence_a(n: int) -> int:
    vals = [1, 3, 6, 33]
    if n < len(vals):
        return vals[n]
    while len(vals) <= n:
        vals.append(vals[-1] + 9 * vals[-2] - 9 * vals[-3])
    return vals[n]


def candidate_digits(n: int) -> list[int]:
    if n == 0:
        return [1]
    if n % 2 == 0:
        k = n // 2
        return [2, 0] * k
    k = (n - 1) // 2
    return [1, 0] + [2, 0] * k


def capacity(t: int, d: int) -> int:
    """Exact brute-force F(t,d) over all t following base-3 digits."""
    if t == 0:
        return 0
    best = 0
    for y in range(3):
        best = max(best, max(d - y, 0) + capacity(t - 1, y))
    return best


def capacity_closed(t: int, d: int) -> int:
    if t == 0:
        return 0
    if t % 2 == 0:
        return t
    return (t - 1) + d


def check_capacity_exhaustively(max_t: int) -> None:
    for t in range(max_t + 1):
        for d in range(3):
            assert capacity(t, d) == capacity_closed(t, d), (t, d, capacity(t, d), capacity_closed(t, d))


def first_occurrences(limit: int, max_variation: int) -> dict[int, int]:
    first: dict[int, int] = {}
    for m in range(1, limit + 1):
        v = down_variation(m)
        if v <= max_variation and v not in first:
            first[v] = m
    return first


def main() -> None:
    max_n = 14

    for n in range(41):
        an = recurrence_a(n)
        ds = candidate_digits(n)
        assert value3(ds) == an, (n, ds, value3(ds), an)
        assert down_variation(an) == n, (n, an, down_variation(an))

    check_capacity_exhaustively(8)

    limit = recurrence_a(max_n)
    first = first_occurrences(limit, max_n)
    for n in range(max_n + 1):
        expected = recurrence_a(n)
        assert first.get(n) == expected, (n, first.get(n), expected)
        print(f"n={n:2d}: first positive integer with down-variation {n} is {expected}; base3={''.join(map(str, candidate_digits(n)))}")

    print(f"PASS: recurrence/digit/down-variation checks for 0<=n<=40")
    print("PASS: exact brute-force capacity formula checks for 0<=t<=8")
    print(f"PASS: exhaustive first-occurrence scan of all positive integers <= {limit} for 0<=n<={max_n}")


if __name__ == "__main__":
    main()
