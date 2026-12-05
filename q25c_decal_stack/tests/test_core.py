import math

import pytest

import q25c_decal_stack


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


def _d():
    return q25c_decal_stack.DecalStack(3)

CASES = [
    ("push", lambda: isinstance(_d().push((0, 0), 'a', 1.0), bool)),
    ("stack_one", lambda: (_d().push((0, 0), 'a', 1.0), _d().stack((0, 0)) == ['a'])[1]),
    ("order", lambda: (_d().push((0, 0), 'b', 2.0), _d().push((0, 0), 'a', 1.0), _d().stack((0, 0)))[2] == ['a', 'b']),
    ("dedup_replace", lambda: (_d().push((0, 0), 'a', 1.0), _d().push((0, 0), 'a', 3.0), _d().size((0, 0)))[2] == 1),
    ("dedup_z", lambda: (_d().push((0, 0), 'a', 1.0), _d().push((0, 0), 'a', 3.0), _d().push((0, 0), 'b', 2.0), _d().stack((0, 0)))[3] == ['b', 'a']),
    ("depth_drop", lambda: (_d().push((0, 0), 'a', 1.0), _d().push((0, 0), 'b', 2.0), _d().push((0, 0), 'c', 3.0), _d().push((0, 0), 'e', 4.0), _d().size((0, 0)))[4] == 3),
    ("dropped_list", lambda: (_d().push((0, 0), 'a', 1.0), isinstance(_d().dropped(), list))[1]),
    ("empty_cell", lambda: _d().stack((9, 9)) == []),
    ("clear", lambda: (_d().push((0, 0), 'a', 1.0), _d().clear(), _d().size((0, 0)) == 0)[2]),
    ("bad_cell", lambda: (_d().push((0, 0), 'a', 1.0), _raises(lambda: _d().push((0,), 'b', 1.0)))[1]),
    ("bool_cell", lambda: (_d().push((0, 0), 'a', 1.0), _raises(lambda: _d().push((True, 0), 'b', 1.0)))[1]),
    ("nan_z", lambda: (_d().push((0, 0), 'a', 1.0), _raises(lambda: _d().push((0, 0), 'b', float('nan'))))[1]),
    ("empty_id", lambda: (_d().push((0, 0), 'a', 1.0), _raises(lambda: _d().push((0, 0), '', 1.0)))[1]),
    ("bad_depth", lambda: (_d().push((0, 0), 'a', 1.0), _raises(lambda: q25c_decal_stack.DecalStack(0)))[1]),
    ("perf_100k", lambda: _under(lambda: [_d().push((i % 31, i % 17), 'd%d' % (i % 5), float(i)) for i in range(100000)], 1.2)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
