import math

import pytest

import q25c_texpage_lru


def _raises(fn):
    try:
        fn()
    except Exception:
        return True
    return False


def _under(fn, limit):
    import time
    t0 = time.perf_counter()
    fn()
    return (time.perf_counter() - t0) <= limit


def _c():
    return q25c_texpage_lru.TexPageCache(10)

CASES = [
    ("load", lambda: isinstance(_c().load(1, 4), bool)),
    ("resident_basic", lambda: (_c().load(1, 4), _c().resident() == [1])[1]),
    ("used", lambda: (_c().load(1, 4), _c().used() == 4)[1]),
    ("hit_true", lambda: (_c().load(1, 4), _c().hit(1))[1] is True),
    ("hit_unknown", lambda: (_c().load(1, 4), _c().hit(9) is False)[1]),
    ("lru_order", lambda: (_c().load(1, 4), _c().load(2, 4), _c().load(3, 4), _c().resident())[3] == [2, 3]),
    ("hit_moves", lambda: (_c().load(1, 4), _c().load(2, 4), _c().hit(1), _c().load(3, 4), _c().resident())[4] == [1, 3]),
    ("used_after_evict", lambda: (_c().load(1, 5), _c().load(2, 5), _c().load(3, 5), _c().used())[3] == 10),
    ("evict_all", lambda: (_c().load(1, 4), _c().load(2, 4), _c().evict_all())[2] == [1, 2]),
    ("empty_after_clear", lambda: (_c().load(1, 4), _c().evict_all(), _c().resident() == [])[2]),
    ("too_large", lambda: (_c().load(1, 4), _raises(lambda: _c().load(2, 11)))[1]),
    ("bool_id", lambda: (_c().load(1, 4), _raises(lambda: _c().load(True, 1)))[1]),
    ("bool_size", lambda: (_c().load(1, 4), _raises(lambda: _c().load(2, True)))[1]),
    ("bad_budget", lambda: (_c().load(1, 4), _raises(lambda: q25c_texpage_lru.TexPageCache(0)))[1]),
    ("perf_200k", lambda: _under(lambda: [(_c().load(i % 50, 1), _c().hit(i % 50)) for i in range(200000)], 1.2)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
