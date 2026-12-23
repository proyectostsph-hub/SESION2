import math

from _comun import ok
import robot_utils as u

assert math.isclose(u.deg2rad(90), math.pi / 2)
assert u.clamp(7, 0, 5) == 5 and u.clamp(-1, 0, 5) == 0
assert u.mean([1, 2, 3, 4]) == 2.5 and u.std([2, 4, 4, 4, 5, 5, 7, 9]) == 2
assert u.moving_average([1, 2, 3, 4, 5], 3) == [2, 3, 4]
assert u.normalize([10, 15, 20]) == [0, 0.5, 1]
for f, a in (
    (u.mean, ([],)),
    (u.clamp, (1, 5, 0)),
    (u.moving_average, ([1], 2)),
    (u.normalize, ([3, 3],)),
):
    try:
        f(*a)
    except ValueError:
        continue
    raise AssertionError(f"{f.__name__}{a} debía lanzar ValueError")
for f in (u.deg2rad, u.clamp, u.mean, u.std, u.moving_average, u.normalize):
    assert f.__doc__ and "return" in f.__annotations__, (
        f"{f.__name__}: docstring y tipos"
    )
ok()
