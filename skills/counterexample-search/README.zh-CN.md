# counterexample-search

[English](README.md) · [执行说明](SKILL.md)

> 检查每个至少有三个顶点且边数不少于顶点数的连通简单图是否都有 Hamilton 圈。

需要 NetworkX。搜索到三个顶点时没有反例。四个顶点时找到三角形外接一条悬挂边。核查边数、连通性、割点以及逐一枚举得到的环数。保留同仓库中的 OpenEvolve 目录。

在完整仓库的当前技能目录运行以下命令。

```bash
python3 scripts/search.py --max-order 3
python3 scripts/search.py --max-order 4
```
