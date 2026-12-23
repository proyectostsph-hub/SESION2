from _comun import N1, ok, run

raiz = N1.parent
assert run("git", "rev-parse", "--git-dir", cwd=raiz).returncode == 0, "falta git init"
n = run("git", "rev-list", "--count", "HEAD", cwd=raiz)
assert n.returncode == 0 and int(n.stdout) >= 2, "necesitas al menos 2 commits"
assert ".venv/" not in run("git", "ls-files", cwd=raiz).stdout, ".venv está en git"
assert run("git", "remote", cwd=raiz).stdout.strip(), "falta el remoto de GitHub"
ok()
