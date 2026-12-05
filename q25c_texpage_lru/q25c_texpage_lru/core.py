"""实现 TexPageCache：按最近最少使用淘汰纹理页，并在预算内维持驻留集合。规格：构造参数 budget 是正整数字节预算，否则抛 ValueError；load(page_id, size) 在页未驻留时尝试装入，页大小超过预算时抛 ValueError，需要腾出空间时按最久未使用顺序淘汰，成功返回 True；hit(page_id) 在驻留时刷新其最近使用位置并返回 True，未驻留返回 False；resident() 按最近使用从旧到新返回驻留页号；used() 返回当前驻留字节数；evict_all() 清空并返回被淘汰页号列表。page_id 与 size 必须是 int 且不能是 bool。结构性要求：维护页号到"""


class TexPageCache:
    """实现 TexPageCache：按最近最少使用淘汰纹理页，并在预算内维持驻留集合。规格：构造参数 budget 是正整数字节预算，否则抛 ValueError；load(page_id, size) 在页未驻留时尝试装入，页大小超过预算时抛 ValueError，需要腾出空间时按最久未使用顺序淘汰，成功返回 True；hit(page_id) 在驻留时刷新其最近使用位置并返回 True，未驻留返回 False；resident() 按最近使用从旧到新返回驻留页号；used() 返回当前驻留字节数；evict_all() 清空并返回被淘汰页号列表。page_id 与 size 必须是 int 且不能是 bool。结构性要求：维护页号到"""

    def __init__(self, budget):
        """构造"""
        raise NotImplementedError

    def load(self, page_id, size):
        """装入页"""
        raise NotImplementedError

    def hit(self, page_id):
        """刷新并查询"""
        raise NotImplementedError

    def resident(self):
        """驻留顺序"""
        raise NotImplementedError

    def used(self):
        """驻留字节"""
        raise NotImplementedError

    def evict_all(self):
        """全部淘汰"""
        raise NotImplementedError

