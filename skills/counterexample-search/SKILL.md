---
name: counterexample-search
description: Search a bounded space for a counterexample, reconstruct exact witnesses and verify every hypothesis and the negated conclusion.
---

## Skill Version Check

Resolve the package symlink. Use Python 3.10+ and Git from the full checkout.
Run `python3 ../../scripts/check_skill_version.py --skill "$PWD/SKILL.md" --task-dir "$TASK_DIR"`
from the physical package directory, with TASK_DIR set to an absolute directory outside the checkout for this task.
Keep pinned sources fixed. On task_version_changed stop and report the change.
If unpinned, show local edits and upstream status before asking which version to keep.
Rerun with --pin after selection. Never overwrite edits or update automatically.
If verification is unavailable, identify the missing evidence.

## Workflow

1. Normalize the statement as a quantified implication. Negate the conclusion with its correct quantifier order. State the domain, symmetry reductions, admissibility rules and search budget.
2. Separate generation from checking. For floating candidates try rational reconstruction with an explicit denominator bound. Re-evaluate the original equations exactly or with a rigorous enclosure. Record rejected candidates and failed hypotheses.
3. For graph claims use [the bounded graph search](scripts/search.py). The graph atlas supplies representatives. The companion verifier enumerates cycles. A cut vertex supplies a short independent proof because removing one vertex of a spanning cycle leaves a connected path.
4. For a periodic iteration include the full state, every update and a distinct-state witness. Exclude prior returns before asserting least period. Check optimality separately.
5. Return the concrete instance, hypothesis checklist, exact contradiction and scope. Exhausting the budget without a witness leaves the general statement open.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.

## Exact witnesses beyond graphs

Use [witnesses.py](scripts/witnesses.py) with [the three inputs](examples/witnesses.json) for the
specific implications below. Each record returns the input, hypothesis checks and certificate.
For a different statement, spell out its own implication and use a separate verifier.

- A continuous polynomial vanishing at both ends of [0,1] need not be nonpositive. Coefficients are in ascending order. Evaluate at the proposed rational point.
- A symmetric matrix with positive diagonal need not be positive semidefinite. Supply a vector with strictly negative quadratic form.
- Orthogonal iteration need not converge. Verify orthogonality, every full-state transition and the first return. A nontrivial periodic orbit has two distinct constant subsequences.

Numerical candidates, failed hypotheses and a bounded search without a witness cannot refute
the claim. A shorter orbit budget can only exclude a return up to that budget for that initial state.
