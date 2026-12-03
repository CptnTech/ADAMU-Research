#!/usr/bin/env python3
"""Public ADAMU four-instrument fixture. Python 3.9+, standard library only.

The explicit DOTS domain below is a public demonstration domain. It reproduces
the published witness/count/rank; it does not purport to disclose the original
research index. All costs are abstract units, not measured hardware time.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product


# DOTS: leftmost 1 is locked. Decimal positions are hundreds, tens, units.
HUNDREDS = (0, 1)
TENS = (5, 7, 8, 9)
UNITS = (1, 3, 5, 7)
RESIDUES = (1, 2, 4)
legal = tuple(sorted(1000 + 100*h + 10*t + u
                     for h, t, u in product(HUNDREDS, TENS, UNITS)
                     if (1000 + 100*h + 10*t + u) % 7 in RESIDUES))
assert len(legal) == 12 and legal[6] == 1171
n = legal[6]

# APWR: exact integer polynomial evaluations at the declared shift n+1.
COEFFICIENTS = (("APW07", -1, -13), ("APW08", -1, -11),
                ("APW04", 1, -35), ("APW06", 1, 5))
m = n + 1
centers = tuple(2*m*m + b*m + c
                for _, b, c in COEFFICIENTS)
assert centers == (2745983, 2745985, 2748305, 2748345)
assert all(8*(2*m*m + b*m + c) == (4*m+b)**2-(b*b-8*c)
           for _, b, c in COEFFICIENTS)

# General Calculus: all C^1 functions on [0,2] with h(0)=h(2)=0 and
# |h'(t)-h'(s)| <= |t-s|/2. The sharp midpoint range is [-1/4,1/4].
# Since 2h(1) = integral_0^1 [h'(t)-h'(2-t)] dt, its magnitude is
# at most integral_0^1 (1-t) dt = 1/2.
# The functions +/-t(2-t)/4 attain both endpoints.
RADIUS = F(1, 4)
ERROR = F(1, 8)  # Fresh adversarial error per query, bounded by this.
assert RADIUS + ERROR == F(3, 8)

# RXA: exactly three single-use threshold queries with positive integer costs.
# Answers are -1 (at/below) or +1 (at/above). Both may be possible at equality.
QUERIES = (("route", 2747145, 1),
           ("low_pair", 2745984, 2),
           ("high_pair", 2748325, 2))


def answers(label_index, query_index):
    """Possible signs after quantifying over the SAME h and fresh error.

    Here all center-to-threshold margins exceed RADIUS+ERROR, so every
    source has just one forced sign; no posterior within an interval is cut.
    """
    threshold = QUERIES[query_index][1]
    delta = F(centers[label_index] - threshold)
    assert abs(delta) > RADIUS + ERROR
    return (-1,) if delta < 0 else (+1,)


def diameter(mask):
    positions = [centers[i] for i in range(len(centers)) if mask & (1 << i)]
    if not positions:
        raise ValueError("diameter() requires a nonempty label mask")
    return F(max(positions) - min(positions)) + 2*RADIUS


def split(mask, query_index):
    return tuple(child for sign in (-1, +1)
                 if (child := sum(1 << i for i in range(len(centers))
                                  if mask & (1 << i)
                                  and sign in answers(i, query_index))))


@lru_cache(None)
def adaptive(mask, available, budget):
    """Return optimum (worst diameter, worst spent cost, first query)."""
    best = (diameter(mask), 0, None)  # Stopping is always allowed.
    for i, (_, _, cost) in enumerate(QUERIES):
        if not (available & (1 << i)) or cost > budget:
            continue
        children = [adaptive(m, available ^ (1 << i), budget-cost)
                    for m in split(mask, i)]
        trial = (max(v[0] for v in children),
                 cost + max(v[1] for v in children), i)
        if trial[:2] < best[:2]:
            best = trial
    return best


def fixed(mask, budget):
    """Enumerate affordable subsets for this forced-sign fixture."""
    best = (diameter(mask), 0, ())
    for size in range(1, len(QUERIES) + 1):
        for subset in combinations(range(len(QUERIES)), size):
            cost = sum(QUERIES[i][2] for i in subset)
            if cost > budget:
                continue
            groups = {}
            for label in range(len(centers)):
                if mask & (1 << label):
                    signs = tuple(answers(label, i) for i in subset)
                    if any(len(s) != 1 for s in signs):
                        raise ValueError("fixed() requires forced singleton signs")
                    transcript = tuple(s[0] for s in signs)
                    groups[transcript] = groups.get(transcript, 0) | (1 << label)
            trial = (max(diameter(group) for group in groups.values()),
                     cost, subset)
            if trial[:2] < best[:2]:
                best = trial
    return best


def main():
    full = (1 << len(centers)) - 1
    available = (1 << len(QUERIES)) - 1
    max_budget = sum(query[2] for query in QUERIES)
    print("DOTS legal parameters:", legal)
    print("Zero-based rank 6:", n, "digits=1|1|7|1, mod 7=", n % 7)
    print("APWR values:", dict(zip((x[0] for x in COEFFICIENTS), centers)))
    print("General Calculus: h(1) in [-1/4, 1/4]; endpoint witnesses +/-t(2-t)/4")
    print("budget | adaptive | worst cost | first query | fixed | fixed cost | fixed subset")
    rows = []
    for budget in range(max_budget + 1):
        a, ac, first = adaptive(full, available, budget)
        f, fc, subset = fixed(full, budget)
        rows.append((a, f))
        print(f"{budget:>6} | {str(a):>8} | {ac:>10} | "
              f"{QUERIES[first][0] if first is not None else '-':>11} | "
              f"{str(f):>5} | {fc:>10} | "
              f"{','.join(QUERIES[i][0] for i in subset) or '-'}")
    assert rows == [(F(4725, 2), F(4725, 2)),
                    (F(81, 2), F(81, 2)),
                    (F(81, 2), F(81, 2)),
                    (F(1, 2), F(5, 2)),
                    (F(1, 2), F(5, 2)),
                    (F(1, 2), F(1, 2))]
    assert (fixed(full, 3)[0] - adaptive(full, available, 3)[0]) / fixed(full, 3)[0] == F(4, 5)
    assert adaptive(full, available, 3)[1] == 3 and fixed(full, 5)[1] == 5
    assert (fixed(full, 5)[1] - adaptive(full, available, 3)[1]) / F(fixed(full, 5)[1]) == F(2, 5)
    # low_pair + high_pair leaves APW08 and APW04 with the same transcript;
    # fixed acquisition needs route to separate them.
    print("Reduction at budget 3: 80% diameter; cost to attain 1/2: 40%")


if __name__ == "__main__":
    main()
