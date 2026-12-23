from _comun import ok, run, sys

r = run(sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests")
print(r.stdout)
assert r.returncode == 0, "hay pruebas fallando"
assert int(r.stdout.split(" passed")[0].split()[-1]) >= 3, "escribe al menos 3 pruebas"
ok()
