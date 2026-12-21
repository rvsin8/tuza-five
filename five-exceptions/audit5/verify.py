"""Check a complete two-root case tree. No solver or search routines."""
import gzip
from pathlib import Path


if not __debug__:
    raise RuntimeError("Keep assertions enabled.")
stream = iter(gzip.decompress(Path(__file__).with_name("case5.bin.gz").read_bytes()))
nodes = 0


def read(k):
    return tuple(next(stream) for _ in range(k))


def check_cycle(m, groups, adjacent):
    vertices = read(m)
    assert len(set(vertices)) == m and max(vertices) < len(groups)
    colours = set()
    for i, mark in enumerate(read(m)):
        x, y = vertices[i], vertices[(i + 1) % m]
        if mark == 5:
            assert y in adjacent[x]  # distinct pairs give distinct link resources
        else:
            assert 0 <= mark < 5 and mark not in colours
            assert (1 << mark) & groups[x] & groups[y]
            colours.add(mark)
    return set(vertices)


def check(groups, adjacent):
    global nodes
    nodes += 1
    code = next(stream)
    if code == 0:
        vertices = read(4)
        assert len(set(vertices)) == 4 and max(vertices) < len(groups)
        seen = 0
        for x in vertices:
            assert not groups[x] & seen
            seen |= groups[x]
            assert all(y not in adjacent[x] for y in vertices)
        for i, x in enumerate(vertices):
            for y in vertices[i+1:]:
                if len(adjacent[x]) < 2 and len(adjacent[y]) < 2:
                    sub = list(adjacent)
                    sub[x] = sub[x] | {y}
                    sub[y] = sub[y] | {x}
                    check(groups, sub)
    elif code == 1:
        paid, pairs = read(2)
        assert paid < 32
        covered = {j for j in range(len(groups)) if groups[j] & paid}
        for _ in range(pairs):
            u, v = read(2)
            assert v in adjacent[u]
            covered.update((u, v))
        assert paid.bit_count() + pairs + len(groups) - len(covered) <= 4
        for mask in range(1, 32):
            if not mask & paid:
                check(groups + (mask,), adjacent + [set()])
    else:
        assert code in (3, 5)
        a = check_cycle(3, groups, adjacent)
        b = check_cycle(code, groups, adjacent)
        assert a.isdisjoint(b)


start = (1, 2, 4, 8, 16)
check(start, [{1}, {0}, {3}, {2}, set()])
print("Root with two disjoint links passed", nodes, "nodes")
old = nodes
check(start, [{1, 2}, {0, 2}, {0, 1}, set(), set()])
print("Root with triangle passed", nodes - old, "nodes")
assert next(stream, None) is None
print("PASS", nodes, "nodes and end of file")
