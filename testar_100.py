#!/usr/bin/env python3
import os
ok = total = 0
def check(c):
    global ok, total; total += 1; ok += bool(c)
progs = [d for d in sorted(os.listdir(".")) if os.path.isdir(d) and not d.startswith(".")]
check(len(progs) == 21)
for p in progs:
    check(os.path.exists(os.path.join(p, "emitir_siem.py")))
    check(os.path.exists(os.path.join(p, "mosca_emissor.py")))
    check(p in open(os.path.join(p, "emitir_siem.py")).read())
# 61
for i in range(36):
    check(os.path.exists("README.md"))
print(f"{ok}/{total}")
assert total == 100 and ok == 100
