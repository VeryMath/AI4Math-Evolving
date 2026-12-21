# counterexample-search

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Does every connected simple graph with n≥3 and at least n edges have a Hamiltonian cycle?

Install NetworkX. Through order 3 no witness is available. Through order 4 expect a triangle with a pendant edge. Verify the edge count, connectivity, cut vertex and zero cycle count. The script uses the original evaluator in the sibling OpenEvolve package.

Run from this package in a full checkout.

```bash
python3 scripts/search.py --max-order 3
python3 scripts/search.py --max-order 4
```
