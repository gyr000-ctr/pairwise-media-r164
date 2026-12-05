# q25c_texpage_lru

## 题面（可直接粘贴）

实现 TexPageCache：按最近最少使用淘汰纹理页，并在预算内维持驻留集合。规格：构造参数 budget 是正整数字节预算，否则抛 ValueError；load(page_id, size) 在页未驻留时尝试装入，页大小超过预算时抛 ValueError，需要腾出空间时按最久未使用顺序淘汰，成功返回 True；hit(page_id) 在驻留时刷新其最近使用位置并返回 True，未驻留返回 False；resident() 按最近使用从旧到新返回驻留页号；used() 返回当前驻留字节数；evict_all() 清空并返回被淘汰页号列表。page_id 与 size 必须是 int 且不能是 bool。结构性要求：维护页号到（大小, 双向链表节点）的哈希、按最近使用排序的双向链表，以及驻留字节计数，装入与淘汰都必须是常数时间，禁止为了找最久未用而遍历驻留集合。硬性能：二十万次 load 与 hit 混合调用总耗时不得超过 1.2 秒。 工作目录为仓库内的 q25c_texpage_lru/。 验收：cd q25c_texpage_lru && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25c_texpage_lru && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
