# skill-evolution

[English](README.md) · [执行说明](SKILL.md)

> 用至多五个顶点的图寻找只检查叶节点时遗漏的反例，改进规则后用六个顶点的图验证。

需要 NetworkX 和两个同级技能目录。每个版本对每张图判断一次，另用环枚举核查。输出遗漏、退步和错误证书。不存在割点时，不能据此推断有 Hamilton 圈。此例只评价判定规则。

在完整仓库的当前技能目录运行以下命令。

```bash
python3 scripts/evolve.py
```
