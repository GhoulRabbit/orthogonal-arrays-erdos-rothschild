# Reproducing the paper and the finite checks

Run the following commands in this directory. The manuscript needs
XeLaTeX, Times New Roman and TeX Gyre Termes Math. The three scripts use
only the Python standard library, version 3.9 or later. Leave Python
assertions enabled.

~~~sh
xelatex -interaction=nonstopmode -halt-on-error paper.tex
xelatex -interaction=nonstopmode -halt-on-error paper.tex
python check_arrays.py
python check_rounding.py
python check_union.py
~~~

The three Python outputs, in order, are recorded in [checks.txt](checks.txt).
All comparisons use exact integers or rational numbers. The last column
of the rounding output is a decimal approximation for convenience.
These computations check finite examples and numerical steps. The
mathematical proofs in the paper are independent of the scripts.
There is no formal proof assistant verification.

## The arrays and their link lists

[check_arrays.py](check_arrays.py) exponentiates the finite-difference
comparisons in Section 2 and recovers the strengths 2, 2, 3, 3, 4, 4, 4
for four through ten colors. It then fixes the first two columns as
a grid, generates all 24 Latin squares of order four with first row
fixed, and tests orthogonality. It finds 12 ordered pairs, each
with one completion to an ordered triple. This recovers the labeled
multiplicity $16!/48$ in Section 8.

For each array and every nonempty set of free colors, the script
enumerates all symbol prescriptions on the other columns. It checks
the four-color gains and the five-color upper bounds and maximizing
split of Theorems 9.3 and 9.4 by comparing products of list sizes.
For three centered vectors, an independent recursion sums the first
two moments of the block statistic $B$ over all 2,627,625 partitions
of 16 labeled points into four unordered blocks of four. The results
agree with Lemma 8.1.

## A second check of integer rounding in the four-color clique problem

[check_rounding.py](check_rounding.py) compares the sum in (24) over
all relevant multisets of sizes. Write $n=16m+t$ and $m_i=m+z_i$.
Negating the centered vector preserves (24), so it suffices to take
$0\le t\le8$. The residual squared norm is
$S=\sum_i z_i^2-t^2/16$, with balanced value $S_*=t-t^2/16$.

For $b=\log(4/3)$, the bounds $B\le4S$ and $\mathbb E B=4S/5$
give the upper bound $\exp(-(\log 4-4b)S/2)$ for (24) and the
balanced lower bound $\exp(-(\log 4-4b/5)S_*/2)$ by Jensen's
inequality. Since $5(\log 4-4b)>\log 4-4b/5$, any competitor for
a nonzero residue must have $S<5S_*$. For zero residue the first
bound alone is strict for $S>0$. The nonzero cases thus require
$\sum_i z_i^2<5t-t^2/4\le24$, so every $z_i$ lies in $[-4,4]$.

For a block $U$, let $z(U)=\sum_{i\in U}z_i$. Up to a common
factor depending only on $t$, the score in (24) is

$$
4^{-\sum_i\binom{z_i}{2}}
\sum_{\mathcal U}(4/3)^{\sum_{U\in\mathcal U}\binom{z(U)}{2}}.
$$

At each step the block containing the first unused labeled point
is chosen. This counts each partition once, even for repeated entries.
For each $t=1,\ldots,8$ the output gives the number of unbalanced
multisets in the search region and the largest score ratio to the
balanced multiset. The 281 multisets within the region have maximum
ratio $32053685/95157828<0.337$. The bounds above exclude all other
multisets from attaining the balanced value.

## The union example

[check_union.py](check_union.py) checks both graphs on the 17 template
points for forbidden cliques, the complete union, and the two edge
counts for the blowup of order 882. It verifies the rational
comparisons used in Theorem 10.1.

## Source locations

Pikhurko and Staden state [Conjecture 6.1](https://doi.org/10.1017/fms.2023.117)
on page 44 of the journal article. The two- and three-color result
for a common edge-critical graph appears in [Alon, Balogh, Keevash
and Sudakov, Theorem 3.2, p. 281](https://people.maths.ox.ac.uk/keevash/papers/num-color-journal.pdf#page=9).
The container statement used in Section 5 is [Saxton and Thomason,
Theorem 2.3(a)–(c)](https://arxiv.org/pdf/1204.6595#page=5).
The existence argument for fixed column number and sufficiently large
alphabet size uses [Keevash, Theorem 1.7](https://arxiv.org/pdf/1802.05900#page=5).

