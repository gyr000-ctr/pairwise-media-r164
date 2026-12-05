import math

import pytest

import q25c_mip_reserve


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


def _m():
    return q25c_mip_reserve.MipReserve(1000)

CASES = [
    ("declare", lambda: isinstance(_m().declare('a', 64, 64, 1.0), bool)),
    ("resolve_type", lambda: (_m().declare('a', 64, 64, 1.0), isinstance(_m().resolve(), dict))[1]),
    ("single", lambda: (_m().declare('a', 8, 8, 1.0), _m().levels('a') >= 1)[1]),
    ("used_positive", lambda: (_m().declare('a', 8, 8, 1.0), _m().used() > 0)[1]),
    ("empty", lambda: isinstance(_m().resolve(), dict)),
    ("retire", lambda: (_m().declare('a', 8, 8, 1.0), _m().retire('a'), _m().resolve() == {})[2]),
    ("demand_order", lambda: (_m().declare('a', 64, 64, 1.0), _m().declare('b', 64, 64, 9.0), _m().levels('b') >= _m().levels('a'))[2]),
    ("budget_squeeze", lambda: (_m().declare('a', 512, 512, 1.0), _m().levels('a') <= 9)[1]),
    ("empty_id", lambda: (_m().declare('a', 8, 8, 1.0), _raises(lambda: _m().declare('', 8, 8, 1.0)))[1]),
    ("bool_w", lambda: (_m().declare('a', 8, 8, 1.0), _raises(lambda: _m().declare('b', True, 8, 1.0)))[1]),
    ("bad_demand", lambda: (_m().declare('a', 8, 8, 1.0), _raises(lambda: _m().declare('b', 8, 8, 0.0)))[1]),
    ("bad_budget", lambda: (_m().declare('a', 8, 8, 1.0), _raises(lambda: q25c_mip_reserve.MipReserve(0)))[1]),
    ("unknown_levels", lambda: (_m().declare('a', 8, 8, 1.0), _raises(lambda: _m().levels('zz')))[1]),
    ("retire_unknown", lambda: (_m().declare('a', 8, 8, 1.0), _m().retire('zz') is False)[1]),
    ("perf_20k", lambda: _under(lambda: ([_m().declare('t%d' % i, 64, 64, float(i)) for i in range(20000)], [_m().resolve() for _ in range(20)]), 1.0)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
