---
name: ai4math-evolving
description: Route AI4Math evolving-agent and iterative skill-improvement tasks to normalized skill packages in this repository.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# AI4Math Evolving

Use this repository as a routing layer for AI4Math evolving-agent workflows.

Concrete skills belong under `skills/<skill-name>/`. Before running a concrete
workflow, open that package and follow its package-local `SKILL.md`, README,
scripts, and references.

## Packages

- [counterexample-search](skills/counterexample-search/SKILL.md) for a bounded witness search and a checkable disproof.
- [skill-evolution](skills/skill-evolution/SKILL.md) for proposing a targeted rule change and comparing versions on held-out cases.

- `skills/openevolve-experiment-workflow/`: evolve algorithms, proof
  candidates, and counterexamples through candidate changes, evaluation,
  mathematical verification, and failure feedback; use OpenEvolve when configured.

## Repository Boundary

- Keep root documentation concise and focused on routing.
- Add new skill packages under `skills/` using kebab-case names.
- Keep generated outputs, private notes, and local staging material out of
  release content.
