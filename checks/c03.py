import math

from _comun import ok
import conversor as c

assert math.isclose(c.deg_a_rad(180), math.pi)
assert c.deg_a_rad(0) == 0 and c.deg_a_rad(-90) < 0
assert math.isclose(c.mm_a_pulg(25.4), 1.0)
assert [c.clasificar(v) for v in (19.9, 20, 30, 30.1)] == [
    "baja",
    "normal",
    "normal",
    "alta",
]
assert [c.fizzbuzz(n) for n in (1, 3, 5, 15)] == ["1", "Fizz", "Buzz", "FizzBuzz"]
ok()
