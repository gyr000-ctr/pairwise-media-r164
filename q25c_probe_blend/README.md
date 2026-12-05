# q25c_probe_blend

## 题面（可直接粘贴）

实现 ProbeBlend：在探针网格上做三线性权重混合，并跳过无效探针重新归一。规格：构造参数 dims 是三个正整数的元组，否则抛 ValueError；set(i, j, k, value) 设置探针，索引越界抛 IndexError，value 必须有限，传 None 表示该探针无效；weights(x, y, z) 返回八个角探针的归一化权重列表，顺序固定为 (i,j,k) 的二进制从 000 到 111；sample(x, y, z) 返回加权值，全部无效时返回 None；valid_count() 返回有效探针数。坐标为浮点，超出网格范围时按边界探针取值。结构性要求：必须维护探针数组与有效位图，并缓存八邻域权重模板，sample 只对有效探针累加后重新归一，禁止对每个角都重新计算一次三线性系数。硬性能：十万次 sample 在 16×16×16 网格上，总耗时不得超过 1.0 秒。 工作目录为仓库内的 q25c_probe_blend/。 验收：cd q25c_probe_blend && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25c_probe_blend && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
