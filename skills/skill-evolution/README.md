# skill-evolution

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Improve a leaf-only certificate for non-Hamiltonicity by finding a missed graph with at most five vertices. Evaluate the candidate on order six only.

Requires NetworkX and both sibling skills. Baseline and candidate each make one decision per graph. The verifier independently enumerates cycles. The script reports the changed rule, every missed case, regressions and false certificates. A non-Hamiltonian graph without a cut vertex remains unresolved by this candidate.

Run from this package in a full checkout.

```bash
python3 scripts/evolve.py
```
