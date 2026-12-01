# Long legal plays in the powerset partition game

[中文证明](中文证明.md) · [English proof (PDF)](proof.pdf) · [LaTeX source](proof.tex) · [Python verifier](verify.py)

Partition all nonempty subsets of an $n$-element set into $m$ nonempty blocks. After an arbitrary first point, an additional point may be chosen from a set disjoint from the chosen points when its block contains another set meeting a chosen point. The conjecture asks whether some terminal play activates at least $\lceil m/2\rceil$ blocks. [Wiesner's original question](https://mathoverflow.net/questions/455120/improved-conjecture-about-partitions-of-the-powerset-without-the-empty-set)

The proof covers **all $n\le7$**, all $m\le8$, and all $n\ge7$ with $m\ge 2^{n-4}-2$. It extends the earlier five-point result. The first uncovered cases have eight points and 9–13 blocks. [Earlier research note](https://github.com/Thaumy810975/lucas-and-two-open-problems)

After fixing a first point, shattering by available witness sets produces a long legal play. The Sauer–Shelah bound therefore limits how many witness sets a short play can support. A second count uses the number of points each subset lacks from the union of its block. At seven points and at most thirteen blocks, these counts force $W\le154$ and $W\ge155$ if every play stops within four moves.

## Reproduce the calculations

Run `python3 verify.py` with Python 3.10 or later. The verifier uses the standard library. It checks 32,768 families of nonempty subsets on four points, both finite counting inequalities, and exact legal-play search for sampled six- and seven-point partitions. Compile the paper with `tectonic proof.tex`.

## AI assistance

Zhang Weizhi (Capital Medical University) initiated the investigation. OpenAI Codex developed the proofs and verification code and drafted the notes. Independent human review has not been recorded.

## License

The verifier uses the [MIT License](LICENSE). The original notes and README use [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
