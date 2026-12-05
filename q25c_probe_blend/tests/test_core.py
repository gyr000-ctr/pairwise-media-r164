import math

import pytest

import q25c_probe_blend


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


def _p():
    return q25c_probe_blend.ProbeBlend((2, 2, 2))

CASES = [
    ("set", lambda: isinstance(_p().set(0, 0, 0, 1.0), bool)),
    ("weights_len", lambda: len(_p().weights(0.0, 0.0, 0.0)) == 8),
    ("weights_sum", lambda: abs(sum(_p().weights(0.3, 0.3, 0.3)) - 1.0) < 1e-9),
    ("sample_corner", lambda: (_p().set(0, 0, 0, 2.0), _p().set(1, 1, 1, 2.0), abs(_p().sample(0.0, 0.0, 0.0) - 2.0) < 1e-9)[2]),
    ("sample_none", lambda: _p().sample(0.0, 0.0, 0.0) is None),
    ("valid_count", lambda: (_p().set(0, 0, 0, 1.0), _p().valid_count() == 1)[1]),
    ("clamp_low", lambda: (_p().set(0, 0, 0, 3.0), abs(_p().sample(-5.0, -5.0, -5.0) - 3.0) < 1e-9)[1]),
    ("clamp_high", lambda: (_p().set(1, 1, 1, 4.0), abs(_p().sample(9.0, 9.0, 9.0) - 4.0) < 1e-9)[1]),
    ("skip_invalid", lambda: (_p().set(0, 0, 0, 1.0), _p().set(1, 1, 1, None), abs(_p().sample(0.5, 0.5, 0.5) - 1.0) < 1e-9)[2]),
    ("out_of_range_set", lambda: (_p().set(0, 0, 0, 1.0), _raises(lambda: _p().set(9, 0, 0, 1.0)))[1]),
    ("bool_index", lambda: (_p().set(0, 0, 0, 1.0), _raises(lambda: _p().set(True, 0, 0, 1.0)))[1]),
    ("nan_value", lambda: (_p().set(0, 0, 0, 1.0), _raises(lambda: _p().set(0, 0, 1, float('nan'))))[1]),
    ("bad_dims", lambda: (_p().set(0, 0, 0, 1.0), _raises(lambda: q25c_probe_blend.ProbeBlend((2, 0, 2))))[1]),
    ("nan_coord", lambda: (_p().set(0, 0, 0, 1.0), _raises(lambda: _p().sample(float('nan'), 0.0, 0.0)))[1]),
    ("perf_100k", lambda: _under(lambda: ([_p().set(0, 0, 0, 1.0), _p().set(1, 1, 1, 2.0)] and [_p().sample(0.5, 0.5, 0.5) for _ in range(100000)]), 1.0)),]


@pytest.mark.parametrize("name,check", CASES, ids=[c[0] for c in CASES])
def test_spec(name, check):
    assert check() is True
