"""Independent check of the finite core step of the cycle rank six theorem.

All graphs tested are simple. We overgenerate by dropping the hypotheses of
connectedness and criticality. For each possible degree sequence we sort the
vertices by degree and, within every tied degree class, put neighbors of
vertex zero before its non-neighbors. This convention is attainable by
relabeling every graph. Counts are of adjacency matrices in that convention,
not isomorphism classes. Python 3.10+, no external packages.
"""
from itertools import combinations, combinations_with_replacement

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def graphs(degrees):
    n = len(degrees)
    owed = list(degrees)
    graph = [set() for _ in range(n)]

    def fill(i):
        if i == n:
            yield graph
            return
        if any(owed[j] > n-i-1 for j in range(i,n)):
            return
        candidates = [j for j in range(i+1,n) if owed[j]]
        for chosen in combinations(candidates, owed[i]):
            if i == 0 and any(j > 1 and degrees[j] == degrees[j-1] and
                              j-1 not in chosen for j in chosen):
                continue
            for j in chosen:
                owed[j] -= 1
                graph[i].add(j)
                graph[j].add(i)
            yield from fill(i+1)
            for j in chosen:
                owed[j] += 1
                graph[i].remove(j)
                graph[j].remove(i)

    yield from fill(0)


def stable(graph, size):
    return any(all(y not in graph[x] for x,y in combinations(S,2))
               for S in combinations(range(len(graph)),size))


def odd_outside(graph, tri):
    """Test for an odd cycle outside tri by attempting a 2-coloring."""
    unused = set(range(len(graph))) - set(tri)
    color = {}
    while unused:
        root = unused.pop()
        stack = [root]
        color[root] = 0
        while stack:
            i = stack.pop()
            for j in graph[i]:
                if j in unused:
                    unused.remove(j)
                    color[j] = 1-color[i]
                    stack.append(j)
                elif color.get(j) == color[i]:
                    return True
    return False


def check(n):
    all_graphs = relevant = 0
    a = (n-3)//2
    for ascending in combinations_with_replacement(range(3,n),n):
        if sum(ascending) % 2 or sum(ascending) > 2*n+10:
            continue
        for graph in graphs(ascending[::-1]):
            all_graphs += 1
            if stable(graph,a+1):
                continue
            relevant += 1
            assert stable(graph,a)    # defect must be three
            if n == 5:
                assert all(len(S)==4 for S in graph)
                continue
            assert any(all(j in graph[i] for i,j in combinations(tri,2))
                       and odd_outside(graph,tri)
                       for tri in combinations(range(n),3)), graph
    assert relevant
    print(f"order {n}: {all_graphs} matrices, {relevant} of defect at least three")


if __name__ == "__main__":
    for order in (5,7,9):
        check(order)
