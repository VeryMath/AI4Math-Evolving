<div align="center">

# AI4Math · Evolving

Agent-led workflows for iterative mathematical experiments, OpenEvolve runs,
evaluation loops, and skill refinement.

[中文说明](README.zh-CN.md) · [Contributors](CONTRIBUTORS.md) · [Skill packages](#skill-packages) · [Installation](#installation) · [Quick start](#quick-start) · [Security model](#security-and-scope)

![version](https://img.shields.io/badge/version-0.2.0-blue)
![skills](https://img.shields.io/badge/skills-3-2ea44f)
![license](https://img.shields.io/badge/license-MIT-green)

</div>

<p align="center">
  If this project helps your work, please consider giving the repository a Star ⭐
  <a href="https://github.com/VeryMath/AI4Math-Evolving"><img alt="GitHub stars" src="https://img.shields.io/github/stars/VeryMath/AI4Math-Evolving?style=social"></a>
</p>

## Changelog
- **2026-12-27** — Add bilingual task discovery, individual preview versions, dependency-aware change reports and offline checks. See the [task catalog](scripts/skill-catalog.json) and [method versions](scripts/skill-version.json).

- **2026-12-21** — Add exact counterexample search and held-out evaluation of Skill revisions.
- **2026-12-10** — Add a host-independent Skill Version Check Protocol with Git Tree SHA update checks, local-change protection, research task version records, and CI validation.
- **2026-12-10** — Corrected the OpenEvolve project validator to return a nonzero exit code when validation fails. [#4](https://github.com/VeryMath/AI4Math-Evolving/pull/4)

## What This Repository Is

This repository is the AI4Math home for evolving-agent workflows. It currently
focuses on bounded OpenEvolve experiment sessions: environment readiness,
algorithm, proof-candidate, and counterexample evolution with mathematical verification and failure feedback.

Use the root page as the public map, then open the package for the concrete
workflow.

## Skill Packages

| Package | Use it for | Start here |
| --- | --- | --- |
| [counterexample-search](skills/counterexample-search/) | Generate and certify witnesses | [Hamiltonian cycles](skills/counterexample-search/README.md) |
| [skill-evolution](skills/skill-evolution/) | Test a rule change against independent cases | [Cut vertices](skills/skill-evolution/README.md) |
| [`openevolve-experiment-workflow`](skills/openevolve-experiment-workflow/) | Evolve algorithms, proof candidates, and counterexamples; evaluate each change and record mathematical verification and failures. | [`README`](skills/openevolve-experiment-workflow/README.md) · [`SKILL`](skills/openevolve-experiment-workflow/SKILL.md) |

## Installation

The recommended path is AI-assisted installation: ask your coding agent to clone or update this repository, read the Skill instructions, install the entrypoints, and verify discovery.

```text
Please install these AI4Math Skills for me.

Repository: https://github.com/VeryMath/AI4Math-Evolving.git
Branch: main
Skill paths:
- skills/counterexample-search
- skills/skill-evolution
- skills/openevolve-experiment-workflow

Steps:
1. Clone or update the repository locally.
2. Read README.md, SKILL.md, AGENTS.md if present, and each target Skill entrypoint.
3. If this environment supports local Skill discovery, link each directory that contains SKILL.md into the local skills directory.
4. Keep shared sibling support directories in place when a Skill depends on them.
5. Verify that the installed Skills are discoverable.
6. Tell me the installed paths, whether a restart is needed, and give me one test prompt.
```

Manual fallback for Codex-style local discovery:

```bash
git clone https://github.com/VeryMath/AI4Math-Evolving.git
cd AI4Math-Evolving
mkdir -p ~/.codex/skills
ln -s "$PWD/skills/counterexample-search" ~/.codex/skills/counterexample-search
ln -s "$PWD/skills/skill-evolution" ~/.codex/skills/skill-evolution
ln -s "$PWD/skills/openevolve-experiment-workflow" ~/.codex/skills/openevolve-experiment-workflow
```

If your agent uses a different local Skill directory, replace `~/.codex/skills` with that configured path.

## Quick Start

Clone the repository and open the package:

```bash
git clone https://github.com/VeryMath/AI4Math-Evolving.git
cd AI4Math-Evolving
```

Start with:

```text
skills/openevolve-experiment-workflow/SKILL.md
```

## Repository Layout

- `README.md` and `README.zh-CN.md`: repository map and installation.
- `SKILL.md`: route tasks to the package.
- `skills/openevolve-experiment-workflow/`: workflow, examples, and references.
- `skills/counterexample-search/` and `skills/skill-evolution/` use the graph evaluator in the original workflow. Keep the three packages together.
- `tests/`: script behavior, metadata, links, and mathematical verification.

Experiment logs, checkpoints, provider settings, and generated outputs belong in
task-local output directories, not in the public root.

## Validation

Install validation dependencies and run the checks from the repository root:

```bash
python -m pip install '.[test]'
mkdir -p .verification/temporary
TMPDIR="$PWD/.verification/temporary" python -m pytest -q
python skills/openevolve-experiment-workflow/examples/mathematical_evolution.py --case all --rounds 10 --output .verification/mathematical-evolution.json
```

The [real-model examples](skills/openevolve-experiment-workflow/examples/model_candidates/README.md)
use JSON candidates with fixed evaluators. A verified `ecnu-max` run is recorded in
[model validation](skills/openevolve-experiment-workflow/references/model-validation.md).
CI runs local mathematical checks without provider credentials.

## Security and Scope

Do not commit provider API keys, plaintext model credentials, `.env` files,
OpenEvolve run logs with secrets, generated checkpoints, or private experiment
outputs. Public examples should be sanitized and safe to redistribute.


## Skill Version Check Protocol

Run `python3 scripts/check_skill_version.py --batch --offline` for a local inventory. Omit
`--offline` to compare with the configured upstream once per repository. To compare two
commits locally, use `python3 scripts/check_skill_version.py --report --base HEAD^1`.
Catalog changes alone keep the selected method. Verify protocol, method and dependency
changes separately. The [project version tool](https://github.com/VeryMath/AI4Math-MathTool)
supports isolated trials, exact project selections and task-specific restoration. Preview
entries require explicit selection. Each check lists its command. The trial record stores execution evidence.

For Co-Math, run `co-math skill-source add --repo /path/to/this/checkout` in the research
project and then `co-math suggest-skills --query "your research question"`. Direct use of a
package remains independent of Co-Math.

Codex, OpenCode, and other coding agents follow the version-check instructions in `SKILL.md` and run the shared checker on first use of a Skill in each research task. No Skillshare installation, agent plugin, or native hook configuration is required. This instruction-based protocol does not guarantee host-enforced invocation; report a version check only when the checker returns a result.

Keep the full Git checkout and existing linked installation; Python 3.10+ and Git are sufficient. The shared checker is `scripts/check_skill_version.py`. Pass the absolute Skill path and a task-specific record directory outside the installed checkout. Checking fetches Git objects without changing working files; update only with approval, and keep the selected version fixed during the task. Isolated Skill copies or archives without Git history cannot establish a source version. Add a dated one-sentence changelog entry to each root README when changing Skills. Run `python -B scripts/test_skill_version.py` and `python -B scripts/check_skill_version.py --validate` to validate maintenance.
