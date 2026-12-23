from _comun import N1, ok, run, sys

P = N1 / "robot_logger"
sys.path.insert(0, str(P))
import stats  # noqa: E402

assert stats.mean([1, 2, 3]) == 2 and stats.std([2, 4, 4, 4, 5, 5, 7, 9]) == 2
assert stats.median([5, 1, 3]) == 3 and stats.median([4, 1, 3, 2]) == 2.5
assert stats.outliers([1, 1, 1, 1, 1, 1, 1, 50]) == [50]
r = run(sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests", cwd=P)
print(r.stdout)
assert r.returncode == 0 and int(r.stdout.split(" passed")[0].split()[-1]) >= 6
ok()
