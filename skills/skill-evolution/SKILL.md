---
name: skill-evolution
description: Improve a mathematical Skill using observed failure cases and compare versions under matched budgets with independent held-out checks and regression reporting.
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

1. Record the baseline revision, actual failing inputs, model, environment, tool permissions, time and call limits. Separate discovery, regression and untouched evaluation cases by mathematical family before proposing changes.
2. Classify each error as routing, missing premise, invalid verification, environment failure or cost overrun. Generate a small change to instructions or a reusable rule on a separate candidate branch. Preserve the baseline, examples and verifier.
3. Run both versions on identical inputs and budgets in clean sessions. Evaluate blindly against the original target. Record pass, fail, blocked and unsupported success separately. Use [compare](scripts/evolve.py) for deterministic Boolean decision rules. Full agent trials also require model, cost and independent run records.
4. List new successes, regressions, resource changes and any newly accepted invalid result. Reject candidates that introduce invalid successes. Treat tiny samples as preliminary. Return the proposed patch and review decision. Do not deploy a candidate automatically.
5. The bundled search improves a sufficient witness rule over a fixed graph family. It cannot measure a language model's performance or certify a general decision procedure.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
