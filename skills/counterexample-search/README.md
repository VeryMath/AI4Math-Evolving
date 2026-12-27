# counterexample-search

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Does every connected simple graph with n≥3 and at least n edges have a Hamiltonian cycle?

Install NetworkX. Through order 3 no witness is available. Through order 4 expect a triangle with a pendant edge. Verify the edge count, connectivity, cut vertex and zero cycle count. The script uses the original evaluator in the sibling OpenEvolve package.

Run from this package in a full checkout.

```bash
python3 scripts/search.py --max-order 3
python3 scripts/search.py --max-order 4
```

## Exact rational checks

Run `python3 scripts/witnesses.py examples/witnesses.json` with Python 3.10+. The supplied
polynomial x(1−x) is positive at 1/2 despite two zero endpoints. The symmetric matrix with
diagonal 1 and off-diagonal 2 has quadratic form −2 at (1,−1). The quarter turn repeats
(1,0) after four steps and misses convergence. See [the exact hypotheses](SKILL.md).
Use integers or rational strings. Decimal JSON numbers stay unverified.
