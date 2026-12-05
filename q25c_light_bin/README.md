# q25c_light_bin

## 题面（可直接粘贴）

实现 LightBin：把光源按覆盖瓦片装箱，每箱有容量上限并支持溢出重排。规格：构造参数 tile_size 是正浮点，cap 是正整数，否则抛 ValueError；add(light_id, x, y, radius) 把光源登记到其覆盖到的所有瓦片上，每累加到超过 cap 的瓦片必须按「到瓦片中心更远者先出局」挤出多余光源，被挤出的光源记入 spill() 列表；tile(tx, ty) 返回该瓦片当前光源号列表，按加入顺序稳定；bin_count() 返回当前非空瓦片数；clear() 清空瓦片与溢出列表。light_id 必须是非空字符串，x 与 y 必须有限浮点，radius 必须为正。结构性要求：必须维护瓦片坐标到光源列表的哈希，以及每个光源覆盖的瓦片集合用于增量移除，禁止每次 add 全量重扫所有瓦片。硬性能：一万个光源逐个加入 32×32 光照网格，总耗时不得超过 1.0 秒。 工作目录为仓库内的 q25c_light_bin/。 验收：cd q25c_light_bin && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25c_light_bin && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
