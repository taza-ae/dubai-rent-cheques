"""Copy the JavaScript library into docs/js/ for the GitHub Pages demo, or check the copy.

    python tools/sync_docs.py          # copy
    python tools/sync_docs.py --check  # fail if docs/js differs from js/src
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "js", "src")
DST = os.path.join(ROOT, "docs", "js")
names = sorted(n for n in os.listdir(SRC) if n.endswith(".js"))
check = "--check" in sys.argv
bad = 0
os.makedirs(DST, exist_ok=True)
for n in names:
    with open(os.path.join(SRC, n), "rb") as fh:
        data = fh.read()
    dst = os.path.join(DST, n)
    old = open(dst, "rb").read() if os.path.exists(dst) else None
    if old != data:
        if check:
            print("differs:", n)
            bad += 1
        else:
            with open(dst, "wb") as fh:
                fh.write(data)
            print("copied", n)
extra = sorted(set(os.listdir(DST)) - set(names))
if extra:
    print("extra files in docs/js:", extra)
    bad += 1
sys.exit(1 if bad else 0)
