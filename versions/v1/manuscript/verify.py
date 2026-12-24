from collections import Counter
from functools import cache
from math import comb
from hashlib import sha256


LIMIT = 12


@cache
def trees(size):
    if size == 1:
        return ((),)
    return tuple(forests(size - 1))


def forests(size, minimum=(1, ())):
    if size == 0:
        yield ()
        return
    for child_size in range(minimum[0], size + 1):
        for child in trees(child_size):
            key = child_size, child
            if key >= minimum:
                for tail in forests(size - child_size, key):
                    yield (child,) + tail


@cache
def statistics(tree):
    if not tree:
        return 1, 0
    children = [statistics(child) for child in tree]
    return 1 + max(height for height, _ in children), 1 + sum(internal for _, internal in children)


def coefficient(size, internal):
    equal = unequal = 0
    for degree in range(size - 4):
        slack = size - 5 - degree
        if 0 <= internal - 3 <= degree:
            equal += comb(degree, internal - 3) * (slack // 2 + 1)
    for degree in range(size - 5):
        slack = size - 6 - degree
        if 0 <= internal - 4 <= degree:
            unequal += comb(degree, internal - 4) * (degree + 1) * (slack + 1)
    return equal + unequal


def check_tall_trees():
    # The children of a fresh root encode a multiset of side trees.
    sides = Counter()
    counts = Counter()
    for size in range(1, LIMIT + 1):
        for tree in trees(size):
            height, internal = statistics(tree)
            counts[size, height, internal - height + 1] += 1
            sides[size - 1, internal - int(bool(tree))] += 1
    cases = nonzero = 0
    for size in range(1, LIMIT + 1):
        for height in range(3, size + 1):
            for d in range(height - 2):
                predicted = sum(
                    sides[m, j] * counts[size - 1 - m, height - 1, d - j]
                    for j in range(d + 1) for m in range(size - 1)
                )
                assert predicted == counts[size, height, d], (size, height, d)
                cases += 1
                nonzero += int(predicted > 0)
    print(f'Tall-tree recurrence agrees in {cases} cases ({nonzero} nonzero), '
          f'0 ≤ d ≤ h − 3 and 3 ≤ h ≤ n ≤ {LIMIT}.')
    print(f'Total trees of sizes 1 through {LIMIT}: {sum(counts.values())}.')


def main():
    oeis = (0, 0, 0, 0, 1, 4, 14, 41, 111, 282, 688, 1627)
    counts = [0]
    print('n  total  nonzero counts by internal vertices')
    for size in range(1, LIMIT + 1):
        classes = trees(size)
        assert len(classes) == len(set(classes))
        observed = Counter(internal for height, internal in map(statistics, classes) if height == internal)
        for internal in range(size + 1):
            assert observed[internal] == coefficient(size, internal), (size, internal)
        counts.append(sum(observed.values()))
        assert counts[size] == oeis[size - 1], size
        if size > 7:
            assert counts[size] == sum(weight * counts[size - lag] for lag, weight in enumerate((5, -7, -1, 8, -4), 1))
        pairs = ', '.join(f'{internal}:{count}' for internal, count in sorted(observed.items()))
        print(f'{size:2} {counts[size]:6}  {pairs or "—"}')
    print(f'Unordered rooted-tree enumeration agrees with the bivariate formula and OEIS A358587 for 1 ≤ n ≤ {LIMIT}.')
    print(f'The signed recurrence holds for 8 ≤ n ≤ {LIMIT} in the same enumeration.')
    check_tall_trees()
    for d in range((LIMIT - 3) // 2 + 1):
        path = ()
        for _ in range(d):
            path = (path,)
        tree = (path, path)
        assert tree in trees(2*d + 3)
        height, internal = statistics(tree)
        assert height == d + 2 and internal - height + 1 == d
    print(f"The two equal paths give ties at height d+2 for 0 <= d <= {d}.")
    for size in range(LIMIT + 1, 201):
        counts.append(sum(w * counts[size-i] for i, w in enumerate((5, -7, -1, 8, -4), 1)))
    table = ''.join(f'{i} {counts[i]}\n' for i in range(1, 201)).encode()
    assert sha256(table).hexdigest() == '8293d260e73d7c2e7a75959a5f0400a32ac0ce4d6a50ffd1204b2f3191eede0a'
    print("All 200 pairs agree with Howroyd's table for A358587.")


if __name__ == '__main__':
    main()
