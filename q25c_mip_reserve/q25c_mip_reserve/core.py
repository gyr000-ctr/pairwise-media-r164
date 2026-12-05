"""实现 MipReserve：按 LOD 需求在字节预算内决定每张贴图可驻留的 mip 级数。规格：构造参数 budget 是正整数，否则抛 ValueError；declare(tex_id, base_w, base_h, demand) 登记贴图，demand 是大于零的浮点，用于排序优先级；resolve() 返回 tex_id 到可驻留级数的映射；各级字节数按 base_w 右移级数乘 base_h 右移级数计算，最小为 1；预算不足时优先砍掉 demand 低的贴图的末级。tex_id 必须是非空字符串，base_w 与 base_h 必须是正整数且不能是 bool。结构性要求：必须维护按 demand 降序的堆"""


class MipReserve:
    """实现 MipReserve：按 LOD 需求在字节预算内决定每张贴图可驻留的 mip 级数。规格：构造参数 budget 是正整数，否则抛 ValueError；declare(tex_id, base_w, base_h, demand) 登记贴图，demand 是大于零的浮点，用于排序优先级；resolve() 返回 tex_id 到可驻留级数的映射；各级字节数按 base_w 右移级数乘 base_h 右移级数计算，最小为 1；预算不足时优先砍掉 demand 低的贴图的末级。tex_id 必须是非空字符串，base_w 与 base_h 必须是正整数且不能是 bool。结构性要求：必须维护按 demand 降序的堆"""

    def __init__(self, budget):
        """构造"""
        raise NotImplementedError

    def declare(self, tex_id, w, h, demand):
        """登记"""
        raise NotImplementedError

    def resolve(self):
        """计算可驻留级数"""
        raise NotImplementedError

    def levels(self, tex_id):
        """单张贴图级数"""
        raise NotImplementedError

    def used(self):
        """已用字节"""
        raise NotImplementedError

    def retire(self, tex_id):
        """退登记"""
        raise NotImplementedError

