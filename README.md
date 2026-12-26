# Orthogonal arrays and the Erdős–Rothschild problem for monochromatic cliques

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0, 26 December 2026

[Paper](paper.pdf) · [Source](paper.tex) · [Checksums](SHA256SUMS)

We prove Pikhurko and Staden’s Conjecture 6.1 for four and five colors and determine the exponent for every fixed number of colors at least four and all sufficiently large forbidden clique orders.

The last section proves that b = 1/2116 works in Problem 6.2, with a counterexample at 10778/777924. The exact critical value is open. For arbitrary numbers of graphs, the threshold has order R to the power −2, with absolute constants, where R is the product of the allowed clique numbers.

## Verification

Compile paper.tex with XeLaTeX until the references stabilize. The fonts are Times New Roman and TeX Gyre Termes Math. The paper gives mathematical proofs. This version does not include a Lean formalization.

Three independent [finite checks](VERIFICATION.md) cover the orthogonal arrays and packing gains, every candidate integer type in the four-color rounding bound, and the 882-vertex example for Problem 6.2. See [the outputs](checks.txt).

## Problem and version links

[Pikhurko and Staden, Conjecture 6.1 and Problem 6.2, p. 44](https://doi.org/10.1017/fms.2023.117) · [Paper page](https://ghoulrabbit.github.io/orthogonal-arrays-erdos-rothschild/) · [Version 1.0](https://github.com/GhoulRabbit/orthogonal-arrays-erdos-rothschild/tree/v1.0) · [Citation](CITATION.cff)

Which graph maximizes the number of four- or five-colorings without a monochromatic K5? How many parts are needed for larger cliques? For large n the unique maximizer is T₁₆(n). If two vertex-disjoint copies in the same color are forbidden, it is K₂ joined to T₁₆(n−2). The results extend to different edge-critical graphs of chromatic number five. In general the optimal reduced patterns are index-one orthogonal arrays whenever the required array exists. We give an exponentially accurate count and a uniform order bound for the deficit threshold in unions of nearly extremal graphs.

Pikhurko 和 Staden 猜想 6.1 的四、五色情形都成立。顶点数充分大时，禁止单色五阶完全图的唯一极值图为均衡完全十六部图。每色改禁两份顶点互不相交的五阶完全图时，唯一极值图在均衡完全十六部图上再添两个彼此相连且与原图全连的顶点。一般情形给出正交表刻画、精确指数及周期因子。问题 6.2 可取 b = 1/2116，最佳常数仍待确定。

Zirun Nie. Orthogonal arrays and the Erdős–Rothschild problem for monochromatic cliques. Preprint, version 1.0, 26 December 2026. https://github.com/GhoulRabbit/orthogonal-arrays-erdos-rothschild/tree/v1.0
