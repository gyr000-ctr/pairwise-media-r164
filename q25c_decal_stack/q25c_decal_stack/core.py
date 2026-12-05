"""实现 DecalStack：给每个格维护按 z 序排列的贴花栈，超出深度时淘汰最底层。规格：构造参数 depth 是正整数，否则抛 ValueError；push(cell, decal_id, z) 把贴花压入格内，同格同 decal_id 重复压入时用较大的 z 替换原值而不是新增；栈超过 depth 时淘汰 z 最小的一条并记入 dropped()；stack(cell) 返回该格自底向上的 decal_id 列表；size(cell) 返回该格条数。cell 必须是 (int, int) 元组且分量不能是 bool，decal_id 必须是非空字符串，z 必须是有限浮点。结构性要求：必须维护格到「按 z 排序的最小堆 + decal_id 到当前 z 的索引」的双结构，重复压入与淘汰都只调整该格的堆与索引，禁止每格全量排序。硬性能：十万次 push 分散在一千个格上，总耗时不得超过 1.2 秒。"""


class DecalStack:
    """实现 DecalStack：给每个格维护按 z 序排列的贴花栈，超出深度时淘汰最底层。规格：构造参数 depth 是正整数，否则抛 ValueError；push(cell, decal_id, z) 把贴花压入格内，同格同 decal_id 重复压入时用较大的 z 替换原值而不是新增；栈超过 depth 时淘汰 z 最小的一条并记入 dropped()；stack(cell) 返回该格自底向上的 decal_id 列表；size(cell) 返回该格条数。cell 必须是 (int, int) 元组且分量不能是 bool，decal_id 必须是非空字符串，z 必须是有限浮点。结构性要求：必须维护格到「按 z 排序的最小堆 + decal_id 到当前 z 的索引」的双结构，重复压入与淘汰都只调整该格的堆与索引，禁止每格全量排序。硬性能：十万次 push 分散在一千个格上，总耗时不得超过 1.2 秒。"""

    def __init__(self, depth):
        """构造"""
        raise NotImplementedError

    def push(self, cell, decal_id, z):
        """压入"""
        raise NotImplementedError

    def stack(self, cell):
        """取栈"""
        raise NotImplementedError

    def size(self, cell):
        """条数"""
        raise NotImplementedError

    def dropped(self):
        """被淘汰的贴花"""
        raise NotImplementedError

    def clear(self):
        """清空"""
        raise NotImplementedError

