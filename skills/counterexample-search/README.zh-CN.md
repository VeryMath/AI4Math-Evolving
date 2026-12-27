# counterexample-search

[English](README.md) · [执行说明](SKILL.md)

> 检查每个至少有三个顶点且边数不少于顶点数的连通简单图是否都有 Hamilton 圈。

需要 NetworkX。搜索到三个顶点时没有反例。四个顶点时找到三角形外接一条悬挂边。核查边数、连通性、割点以及逐一枚举得到的环数。保留同仓库中的 OpenEvolve 目录。

在完整仓库的当前技能目录运行以下命令。

```bash
python3 scripts/search.py --max-order 3
python3 scripts/search.py --max-order 4
```

## 有理数反例

使用 Python 3.10 以上版本运行 `python3 scripts/witnesses.py examples/witnesses.json`。
连续函数 x(1−x) 在区间两端为零，在 1/2 处为 1/4。对角元为 1、另两个元素为 2 的二阶对称矩阵在向量 (1,−1) 处的二次型为 −2。
从 (1,0) 出发，每次逆时针旋转 90 度，第四步首次回到起点。不同余数类给出不同的常值子序列，所以原序列不收敛。
使用整数或有理数字符串。JSON 浮点数只登记为数值候选。未找到反例时只能说明已检查的范围。
