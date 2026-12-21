"""Generate a proof tree for cover five on five distinguished resources."""
from collections import Counter
import gzip
from itertools import combinations
from pathlib import Path


def find_cover(supports, links):
    """Find a cover with at most four colours, links or single groups."""
    def pair_up(left, budget):
        if len(left) <= budget:
            return []
        if len(left) <= 2 * budget:
            for x, y in sorted(links):
                if x in left and y in left:
                    sub = pair_up(left - {x, y}, budget - 1)
                    if sub is not None:
                        return [x, y] + sub
        return None

    for paid in sorted(range(31), key=int.bit_count, reverse=True):
        left = {i for i, s in enumerate(supports) if not paid & s}
        pairs = pair_up(left, 4 - paid.bit_count())
        if pairs is not None:
            return paid, pairs
    raise RuntimeError(("unresolved node", supports, links))


def cycles(supports, links):
    """Search simple cycles using distinct resources within each cycle."""
    n = len(supports)
    neighbours = [{} for _ in range(n)]
    for x, y in combinations(range(n), 2):
        mask = supports[x] & supports[y]
        if (x, y) in links:
            mask |= 1 << (5 + x * n + y)
        if mask:
            neighbours[x][y] = neighbours[y][x] = mask

    def walk(path, used, marks, order, occupied):
        for y, mask in neighbours[path[-1]].items():
            if y in occupied or y < path[0]:
                continue
            if len(path) == order:
                if y == path[0] and mask & ~used:
                    closing = mask & ~used
                    index = (closing & -closing).bit_length() - 1
                    yield path + marks + [min(5, index)]
            elif y not in path:
                mask &= ~used
                while mask:
                    bit = mask & -mask
                    mask -= bit
                    code = min(5, bit.bit_length() - 1)
                    yield from walk(path + [y], used | bit, marks + [code],
                                    order, occupied)

    for i in range(n):
        for triangle in walk([i], 0, [], 3, []):
            for j in range(n):
                if j not in triangle[:3]:
                    for order in (3, 5):
                        for other in walk([j], 0, [], order, triangle[:3]):
                            return [order] + triangle + other
    return None


def prove(supports, links, out, stats):
    n = len(supports)
    stats['nodes'] += 1
    stats['max_groups'] = max(stats['max_groups'], n)
    degree = [sum(i in e for e in links) for i in range(n)]

    for four in combinations(range(n), 4):
        if any((x, y) in links or supports[x] & supports[y]
               for x, y in combinations(four, 2)):
            continue
        stats['quad'] += 1
        out.extend([0, *four])
        for x, y in combinations(four, 2):
            if degree[x] < 2 and degree[y] < 2:
                prove(supports, links | {(x, y)}, out, stats)
        return

    pair = cycles(supports, links)
    if pair is not None:
        stats['3+' + str(pair[0])] += 1
        out.extend(pair)
        return

    paid, pairs = find_cover(supports, links)
    out.extend([1, paid, len(pairs) // 2, *pairs])
    stats['extend'] += 1
    for s in range(1, 32):
        if s & paid == 0:
            prove(supports + [s], links, out, stats)


def main():
    out = bytearray()
    for initial in ({(0, 1), (2, 3)}, {(0, 1), (0, 2), (1, 2)}):
        stats = Counter()
        prove([1, 2, 4, 8, 16], initial, out, stats)
        print(dict(sorted(stats.items())))
    path = Path(__file__).with_name("case5.bin.gz")
    path.write_bytes(gzip.compress(bytes(out), mtime=0))
    print("bytes before compression", len(out))


if __name__ == '__main__':
    main()
