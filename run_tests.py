# Name: Your Name | Roll No: Your RollNo
"""Automated test runner. Usage: python run_tests.py
Feeds each test's input to its program and checks the expected output and files."""
import json, os, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
cases = json.load(open(os.path.join(here, "test_cases.json")))
passed = 0
for c in cases:
    cwd = os.path.join(here, f"Unit_{c['unit']}")
    r = subprocess.run([sys.executable, c["script"]], cwd=cwd, input=c["input"],
                       capture_output=True, text=True, timeout=120)
    out = r.stdout + r.stderr
    ok = (r.returncode == 0 and all(e in out for e in c["expect"])
          and all(os.path.exists(os.path.join(cwd, f)) for f in c["files"]))
    passed += ok
    print(f"[{'PASS' if ok else 'FAIL'}] Q{c['program']} {c['id']}: {c['name']}")
print(f"\n{passed}/{len(cases)} tests passed")
sys.exit(0 if passed == len(cases) else 1)
