"""Reads the JavaScript answers from tools/crosscheck.mjs and checks Python agrees.

    node tools/crosscheck.mjs | python tools/crosscheck.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "python"))

import rent_cheques as rc  # noqa: E402

bad = 0
n = 0
for line in sys.stdin:
    if not line.strip():
        continue
    o = json.loads(line)
    n += 1
    if o["t"] == "a":
        got = (rc.words_en(o["fils"]), rc.words_ar(o["fils"]), rc.words_ar(o["fils"], hundred="مئة"))
        if got != (o["en"], o["ar"], o["ar2"]):
            bad += 1
            print("amount differs:", o["fils"], got, file=sys.stderr)
        continue
    inp = dict(o["input"])
    rent, start = inp.pop("rent"), inp.pop("start")
    try:
        result = rc.schedule(rent, start, **inp)
    except (rc.AmountError, rc.ScheduleError) as e:
        if o.get("error") != type(e).__name__:
            bad += 1
            print("error differs:", o["input"], e, file=sys.stderr)
        continue
    if "error" in o or result != o["result"] or rc.to_csv(result) != o["csv"] \
            or rc.to_ics(result, "20270101T090000Z") != o["ics"]:
        bad += 1
        print("schedule differs:", o["input"], file=sys.stderr)
print("%d cases, %d differ" % (n, bad))
sys.exit(1 if bad or n < 1000 else 0)
