from collections import Counter
from itertools import product
from math import comb


def genus(parts):
    n = sum(map(len, parts))
    previous = [None]*n
    for block in parts:
        for i, v in enumerate(block):
            previous[v] = block[i-1]
    permutation = [previous[(i+1) % n] for i in range(n)]
    remaining = set(range(n))
    cycles = 0
    while remaining:
        j = next(iter(remaining))
        while j in remaining:
            remaining.remove(j)
            j = permutation[j]
        cycles += 1
    numerator = n-2-cycles
    assert numerator >= 0 and numerator % 2 == 0
    return numerator//2


for n in range(3, 12):
    counts = Counter()
    for tail in product(range(3), repeat=n-1):
        word = (0,)+tail
        if not (1 in word and 2 in word and word.index(1) < word.index(2)):
            continue
        parts = [[i for i, c in enumerate(word) if c == b] for b in range(3)]
        counts[genus(parts)] += 1
    for g in range(n+1):
        expected = (4**(g+1)-1)//3 * (comb(n,2*g+3)+2*comb(n,2*g+4))
        assert counts[g] == expected
    print(n, dict(sorted(counts.items())))
