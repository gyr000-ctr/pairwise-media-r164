# q25c_mip_reserve

## 题面（可直接粘贴）

实现 MipReserve：按 LOD 需求在字节预算内决定每张贴图可驻留的 mip 级数。规格：构造参数 budget 是正整数，否则抛 ValueError；declare(tex_id, base_w, base_h, demand) 登记贴图，demand 是大于零的浮点，用于排序优先级；resolve() 返回 tex_id 到可驻留级数的映射；各级字节数按 base_w 右移级数乘 base_h 右移级数计算，最小为 1；预算不足时优先砍掉 demand 低的贴图的末级。tex_id 必须是非空字符串，base_w 与 base_h 必须是正整数且不能是 bool。结构性要求：必须维护按 demand 降序的堆（同级按登记顺序稳定），并维护已分配字节累计，每次增删只调整受影响的堆元素与累计值，禁止每次 resolve 重新全量排序。硬性能：两万个贴图上连续 resolve 二十次，总耗时不得超过 1.0 秒。 工作目录为仓库内的 q25c_mip_reserve/。 验收：cd q25c_mip_reserve && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25c_mip_reserve && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
