<div align="center">

# AI4Math · 演化式工作流

面向迭代数学实验、OpenEvolve 运行、评估循环和技能改进的 agent-led workflow。

[English](README.md) · [贡献者](CONTRIBUTORS.md) · [技能包](#技能包) · [安装](#安装) · [快速开始](#快速开始) · [安全边界](#安全边界)

![version](https://img.shields.io/badge/version-0.2.0-blue)
![skills](https://img.shields.io/badge/skills-3-2ea44f)
![license](https://img.shields.io/badge/license-MIT-green)

</div>

<p align="center">
  如果这个项目对你有帮助，欢迎为仓库点 Star ⭐
  <a href="https://github.com/VeryMath/AI4Math-Evolving"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/VeryMath/AI4Math-Evolving?style=social"></a>
</p>

## 更新记录
- **2026-12-27** — 增加双语任务检索、独立预览版本、依赖变化报告和离线检查，详见[任务目录](scripts/skill-catalog.json)和[方法版本](scripts/skill-version.json)。

- **2026-12-21** — 新增反例搜索、精确核查和技能规则的留出评测。
- **2026-12-10** — 增加统一的 Skill 版本检查规范，基于 Git Tree SHA 检查更新，保护本地修改并记录科研任务版本，提供 CI 验证。
- **2026-12-10** — 修正 OpenEvolve 项目验证器，验证失败时返回非零退出码。 [#4](https://github.com/VeryMath/AI4Math-Evolving/pull/4)

## 这个仓库是什么

这个仓库是 AI4Math 演化式 agent workflow 的技能入口。目前重点是有边界的 OpenEvolve 实验会话：对算法、证明候选和反例逐轮修改、评估、数学核查，并记录失败反馈。

根 README 负责说明地图；真正执行任务时，请进入对应的 `skills/` 子目录。

## 技能包

| 包 | 适用任务 | 入口 |
| --- | --- | --- |
| [counterexample-search](skills/counterexample-search/) | 搜索反例并提供可复核证书 | [Hamilton 圈](skills/counterexample-search/README.zh-CN.md) |
| [skill-evolution](skills/skill-evolution/) | 比较新旧规则在留出题上的表现 | [割点判据](skills/skill-evolution/README.zh-CN.md) |
| [`openevolve-experiment-workflow`](skills/openevolve-experiment-workflow/) | 演化算法、证明候选和反例，逐轮评估修改，记录数学核查与失败反馈。 | [`README`](skills/openevolve-experiment-workflow/README.md) · [`SKILL`](skills/openevolve-experiment-workflow/SKILL.md) |

## 安装

推荐方式是 AI 自动安装：让你的 coding agent 自己 clone 或更新仓库、读取 Skill 说明、安装入口并验证 discovery。

```text
请帮我安装这些 AI4Math Skills。

仓库：https://github.com/VeryMath/AI4Math-Evolving.git
分支：main
Skill 路径：
- skills/counterexample-search
- skills/skill-evolution
- skills/openevolve-experiment-workflow

请执行：
1. 本地 clone 或更新仓库。
2. 读取 README.md、SKILL.md、AGENTS.md（如果存在）以及每个目标 Skill 入口。
3. 如果当前环境支持本地 Skill discovery，把每个包含 SKILL.md 的目录链接到本地 skills 目录。
4. 如果某个 Skill 依赖相邻的共享支持目录，请保留这些 sibling 目录。
5. 验证安装后的 Skills 是否可被发现。
6. 告诉我安装路径、是否需要重启 agent，并给我一个测试 prompt。
```

Codex 风格本地 discovery 的手工 fallback：

```bash
git clone https://github.com/VeryMath/AI4Math-Evolving.git
cd AI4Math-Evolving
mkdir -p ~/.codex/skills
ln -s "$PWD/skills/counterexample-search" ~/.codex/skills/counterexample-search
ln -s "$PWD/skills/skill-evolution" ~/.codex/skills/skill-evolution
ln -s "$PWD/skills/openevolve-experiment-workflow" ~/.codex/skills/openevolve-experiment-workflow
```

如果你的 agent 使用别的本地 Skill 目录，把 `~/.codex/skills` 替换成对应配置路径。

## 快速开始

克隆仓库并打开技能包：

```bash
git clone https://github.com/VeryMath/AI4Math-Evolving.git
cd AI4Math-Evolving
```

从这里开始：

```text
skills/openevolve-experiment-workflow/SKILL.md
```

## 仓库结构

- `README.md` 与 `README.zh-CN.md`：仓库说明与安装入口。
- `SKILL.md`：引导任务使用对应技能包。
- `skills/openevolve-experiment-workflow/`：工作流程、示例与参考资料。
- `skills/counterexample-search/` 和 `skills/skill-evolution/` 共用原工作流程中的图论检查程序。请保留三个同级目录。
- `tests/`：脚本行为、元信息、链接与数学验证。

实验日志、checkpoint、provider 设置和生成输出应放在任务本地输出目录，不要放在公开根目录。

## 验证

从仓库根目录安装验证依赖并运行检查：

```bash
python -m pip install '.[test]'
mkdir -p .verification/temporary
TMPDIR="$PWD/.verification/temporary" python -m pytest -q
python skills/openevolve-experiment-workflow/examples/mathematical_evolution.py --case all --rounds 10 --output .verification/mathematical-evolution.json
```

[真实模型案例](skills/openevolve-experiment-workflow/examples/model_candidates/README.md)使用 JSON 候选和固定评估器。已完成的 `ecnu-max` 运行见[验证记录](skills/openevolve-experiment-workflow/references/model-validation.md)。CI 无需服务密钥即可执行本地数学检查。

## 安全边界

不要提交 provider API key、明文模型凭证、`.env` 文件、含密钥的 OpenEvolve 日志、生成 checkpoint 或私有实验输出。公开示例应脱敏并确认可以再分发。


## Skill 版本检查规范

运行 `python3 scripts/check_skill_version.py --batch --offline` 查看本地版本。去掉 `--offline` 后，每个仓库只查询一次上游。
用 `python3 scripts/check_skill_version.py --report --base HEAD^1` 比较本地提交。仅修改目录时沿用原方法。检查程序、方法和依赖发生变更时分别核对。
[项目版本工具](https://github.com/VeryMath/AI4Math-MathTool)支持独立试用、项目版本固定和任务恢复。预览版需要明确选择。清单中的检查指令与运行结果分别记录。

使用 Co-Math 时，可在研究项目中运行 `co-math skill-source add --repo /path/to/this/checkout` 登记当前仓库，再用 `co-math suggest-skills --query "研究问题"` 查找方法。单个 Skill 也可独立使用。

Codex、OpenCode 及其他 Coding Agent 统一按照 `SKILL.md` 中的版本检查指令，在科研任务首次使用对应 Skill 时运行公共检查程序。无需安装 Skillshare、Agent 插件或配置原生 Hook。该规范依赖 Agent 执行指令，无法保证宿主强制触发检查；应以检查程序的返回结果为准。

保留完整 Git 仓库并使用原有链接安装方式，Python 3.10+ 和 Git 即可运行检查，无需额外管理工具。版本检查由 `scripts/check_skill_version.py` 提供；使用绝对 Skill 路径与科研任务专用的版本记录目录（位于安装仓库之外）。检查只获取 Git 对象，不修改工作目录；用户批准后才更新，任务开始后保持选定版本。单独复制 Skill 或无 Git 历史的压缩包无法验证来源版本，请保留原始仓库。更新 Skill 时，在中英文 README 各增加一条日期和一句说明，CI 会检查。运行 `python -B scripts/test_skill_version.py` 和 `python -B scripts/check_skill_version.py --validate` 可验证维护机制。
