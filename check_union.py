"""Check the two 17-point templates and the rational deficit bound of Section 10."""
from itertools import combinations, product
from fractions import Fraction as F

grid = list(product(range(4), repeat=2))
points = grid + [None]
diagonals = ({(0, 0), (1, 1)}, {(1, 0), (0, 1)})


def adjacent(a, u, v):
    if u is None or v is None:
        z = v if u is None else u
        return z[a] >= 2 or z in diagonals[a]
    return u[a] != v[a] and {u, v} != diagonals[a]


graphs = [{(u, v) for u, v in combinations(points, 2) if adjacent(a, u, v)}
          for a in range(2)]
for graph in graphs:
    assert not any(all(edge in graph for edge in combinations(clique, 2))
                   for clique in combinations(points, 5))
assert len(graphs[0] | graphs[1]) == 17 * 8
weight = {z: (55, 58, 49)[sum(x < 2 for x in z)] for z in grid}
weight[None] = 2
N = sum(weight.values())
E = [sum(weight[u] * weight[v] for u, v in graph) for graph in graphs]
M = F(sum(v**2 for v in weight.values()), N*N)
loss = F(3, 2) - F(2*sum(E), N*N)
assert N == 882 and 16*M < 1
assert loss == F(10778, 777924) < F(1, 72)
print('N, two edge counts, M, Delta:', N, E, M, loss)
# Rational outward bounds for the final comparison in the two-graph case.
assert F(3605, 1000)**2 < 13 < F(3606, 1000)**2
assert F(2237, 1000)**2 > 5 and F(775, 1000)**2 > F(3, 5)
assert (F(3606, 1000) + 1/(12*F(3605-2237, 1000)))*F(775, 1000) < F(46, 16)
assert F(40, 99)**2 * F(2, 3) < F(1, 9)
assert (6 - F(45, 100))**2 > 49 * F(3, 5) and F(45, 100)**2 > F(1, 5)
print('All comparisons passed.')
