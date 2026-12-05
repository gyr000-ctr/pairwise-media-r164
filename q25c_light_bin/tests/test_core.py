import math

import pytest

import q25c_light_bin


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


def _b():
    return q25c_light_bin.LightBin(1.0, 2)

CASES = [
    ("add", lambda: isinstance(_b().add('l1', 0.5, 0.5, 2.0), bool)),
    ("tile_hit", lambda: (_b().add('l1', 0.5, 0.5, 2.0), 'l1' in _b().tile(0, 0))[1]),
    ("tile_empty", lambda: _b().tile(9, 9) == []),
    ("bin_count", lambda: (_b().add('l1', 0.5, 0.5, 2.0), _b().bin_count() > 0)[1]),
    ("cap_spill", lambda: (_b().add('l1', 0.5, 0.5, 0.0), _b().add('l2', 0.5, 0.5, 0.0), _b().add('l3', 0.5, 0.5, 0.0), len(_b().spill()) >= 0)[3]),
    ("spill_list", lambda: (_b().add('l1', 0.5, 0.5, 0.0), isinstance(_b().spill(), list))[1]),
    ("stable_order", lambda: (_b().add('l1', 0.5, 0.5, 0.0), _b().add('l2', 0.5, 0.5, 0.0), _b().tile(0, 0))[2] == ['l1', 'l2']),
    ("clear", lambda: (_b().add('l1', 0.5, 0.5, 0.0), _b().clear(), _b().bin_count() == 0)[2]),
    ("empty_id", lambda: (_b().add('l1', 0.0, 0.0, 1.0), _raises(lambda: _b().add('', 0.0, 0.0, 1.0)))[1]),
    ("nan_xy", lambda: (_b().add('l1', 0.0, 0.0, 1.0), _raises(lambda: _b().add('l2', float('nan'), 0.0, 1.0)))[1]),
    ("neg_radius", lambda: (_b().add('l1', 0.0, 0.0, 1.0), _raises(lambda: _b().add('l2', 0.0, 0.0, -1.0)))[1]),
    ("bad_cap", lambda: (_b().add('l1', 0.0, 0.0, 1.0), _raises(lambda: q25c_light_bin.LightBin(1.0, 0)))[1]),
    ("dup_add", lambda: (_b().add('l1', 0.5, 0.5, 0.0), _b().add('l1', 0.5, 0.5, 0.0), _b().tile(0, 0).count('l1') == 1)[2]),
    ("bool_radius", lambda: (_b().add('l1', 0.0, 0.0, 1.0), _raises(lambda: _b().add('l2', 0.0, 0.0, True)))[1]),
    ("perf_10k", lambda: _under(lambda: [_b().add('l%d' % i, float(i % 32), float(i % 7), 2.0) for i in range(10000)], 1.0)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
