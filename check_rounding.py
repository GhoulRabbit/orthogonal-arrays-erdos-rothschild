"""Independent check of the four-color K5 rounding bound. Python 3.9+.

After centering, write S for the sum of squares. The optimum must have
S < 5*S_balanced for nonzero residue by the bounds in Section 8.
For 1 <= t <= 8 this gives sum(z_i^2) < 5*t - t*t/4 <= 24.
The recursive score sums over all labeled points in unordered blocks,
using the first unplaced point to choose each next block.
"""
from fractions import Fraction as F
from functools import cache
from itertools import combinations

@cache
def blocks(z):
    if not z:
        return F(1)
    total = F(0)
    for J in combinations(range(1, len(z)), 3):
        v = z[0] + sum(z[j] for j in J)
        rest = tuple(z[i] for i in range(1, len(z)) if i not in J)
        total += F(4, 3)**(v*(v-1)//2)*blocks(rest)
    return total

def score(z):
    return blocks(z)*F(1,4)**sum(x*(x-1)//2 for x in z)

def vectors(n, t, h, lo=-4):
    if n==0:
        if t==0:
            yield ()
        return
    if t < n*lo or t*t > n*h:
        return
    for x in range(lo, min(4, t//n)+1):
        if x*x <= h:
            for y in vectors(n-1, t-x, h-x*x, x):
                yield (x,)+y

def main():
    for t in range(1,9):
        flat = (0,)*(16-t)+(1,)*t
        candidates = [z for z in vectors(16,t,(80*t - 4*t*t-1)//16) if z!=flat]
        ratio,z = max(((score(z)/score(flat),z) for z in candidates),default=(F(0),()))
        print(t, len(candidates), ratio, float(ratio))
        assert ratio < F(3,4)

if __name__ == "__main__":
    main()

