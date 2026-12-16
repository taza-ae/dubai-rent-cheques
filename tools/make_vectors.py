"""Rebuild tests/amounts.json, tests/schedules.json and tests/amounts-words.csv.

The words come from the Python library; the JavaScript tests must reproduce
every one of them. Hand-checked cases with their sources live separately in
tests/golden.json and are never generated.

    python tools/make_vectors.py
"""
import csv
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "python"))

import rent_cheques as rc  # noqa: E402


def lcg(seed):
    state = seed
    while True:
        state = (state * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        yield state >> 11


def tags(fils):
    d, f = divmod(fils, 100)
    out = []
    r = d % 100
    if d == 0:
        out.append("no-dirhams")
    elif d == 1:
        out.append("one")
    elif d == 2:
        out.append("dual")
    elif r == 0:
        out.append("round")
    elif r <= 2:
        out.append("ends-1-2-after-100")
    elif r <= 10:
        out.append("3-10-plural")
    else:
        out.append("11-99-accusative")
    for size, name in ((10**9, "billions"), (10**6, "millions"), (10**3, "thousands")):
        if d >= size:
            c = d // size % 1000
            if c == 2:
                out.append(name + "-dual")
            elif c % 100 in (1, 2) and c > 100:
                out.append(name + "-count-ends-1-2")
            break
    if f:
        out.append("fils")
    return out


def amount_case(fils):
    d = fils // 100
    return {
        "fils": fils,
        "amount": rc.format_aed(fils),
        "tags": tags(fils),
        "en": rc.words_en(fils),
        "en_no_and": rc.words_en(fils, use_and=False),
        "en_title": rc.words_en(fils, case="title"),
        "ar": rc.words_ar(fils),
        "ar_mia": rc.words_ar(fils, hundred="مئة"),
        "number_en": rc.number_en(d),
        "number_ar": rc.number_ar(d),
    }


def amounts():
    seen = set()
    out = []

    def add(fils):
        if fils not in seen and 0 <= fils <= rc.MAX_FILS:
            seen.add(fils)
            out.append(amount_case(fils))

    for d in range(0, 1001):          # every whole dirham amount 0-1,000
        add(d * 100)
    for f in range(1, 100):           # every fils amount
        add(f)
    for d in (1, 2, 3, 11, 101, 1000):
        for f in (1, 2, 3, 10, 11, 25, 50, 99):
            add(d * 100 + f)
    special = [1001, 1002, 1003, 1010, 1011, 1100, 1101, 1102, 2000, 2001, 2002, 2100, 2200,
               3000, 10000, 10001, 11000, 12000, 12500, 13000, 20000, 21000, 22000, 99000, 100000,
               100001, 101000, 102000, 103000, 110000, 111000, 200000, 201000, 202000, 250000,
               300000, 999999, 1000000, 1000001, 1001000, 2000000, 2002000, 3000000, 11000000,
               12000000, 100000000, 101000000, 102000000, 200000000, 1000000000, 2000000000,
               3000000000, 11000000000, 101000000000, 999999999999]
    for d in special:
        add(d * 100)
    add(rc.MAX_FILS)
    rng = lcg(20261217)
    for digits in range(4, 15):       # a wide sample above 1,000 dirhams
        for _ in range(160):
            add(next(rng) % (10 ** digits))
    for _ in range(400):              # typical Dubai rents and cheques
        add((next(rng) % 600000 + 1000) * 100)
    out.sort(key=lambda c: c["fils"])
    return out


SCHEDULE_INPUTS = []
for cheques in range(1, 13):
    SCHEDULE_INPUTS.append({"rent": "120000", "start": "2027-01-01", "cheques": cheques})
    SCHEDULE_INPUTS.append({"rent": "87,555.55", "start": "2027-01-31", "cheques": cheques,
                            "rounding": "last", "weekend": "next"})
    SCHEDULE_INPUTS.append({"rent": "65000", "start": "2028-02-29", "cheques": cheques,
                            "month_end": "keep", "weekend": "previous", "deposit": "3250"})
SCHEDULE_INPUTS += [
    {"rent": 95000, "start": "2027-03-31", "cheques": 4, "deposit": "4750", "deposit_date": "2027-03-20",
     "weekend": "next"},
    {"rent": "100000", "start": "2027-01-30", "cheques": 6, "whole_dirhams": False},
    {"rent": "100000.10", "start": "2027-08-15", "cheques": 3, "rounding": "last"},
    {"rent": "55000", "start": "2027-06-01", "cheques": 2, "term_months": 6},
    {"rent": "250000", "start": "2027-12-31", "cheques": 12, "term_months": 24, "month_end": "keep"},
    {"rent": "48000", "start": "2027-04-30", "cheques": 4, "weekend": "next", "weekend_days": [5, 6]},
    {"rent": "48000", "start": "2027-04-30", "cheques": 4, "weekend": "next", "weekend_days": [5, 6, 7]},
    {"rent": "1", "start": "2027-01-01", "cheques": 1},
    {"rent": "0.12", "start": "2027-01-01", "cheques": 12, "whole_dirhams": False},
    {"rent": "999999999999.99", "start": "2027-01-01", "cheques": 7},
    {"rent": "١٢٠٬٠٠٠", "start": "2027-05-05", "cheques": 4, "hundred": "مئة", "use_and": False},
]


def schedules():
    out = []
    for inp in SCHEDULE_INPUTS:
        kw = {k: v for k, v in inp.items() if k not in ("rent", "start")}
        result = rc.schedule(inp["rent"], inp["start"], **kw)
        out.append({
            "input": inp,
            "result": result,
            "csv": rc.to_csv(result),
            "ics": rc.to_ics(result, "20270101T090000Z"),
        })
    return out


def dump(about, cases):
    """One case per line: readable diffs, smaller file."""
    head = json.dumps({"about": about, "count": len(cases)}, ensure_ascii=False)[:-1]
    body = ",\n".join("  " + json.dumps(c, ensure_ascii=False, separators=(",", ":")) for c in cases)
    return head + ',\n "cases": [\n' + body + "\n ]\n}\n"


def write(path, text):
    full = os.path.join(ROOT, path)
    old = None
    if os.path.exists(full):
        with open(full, encoding="utf-8", newline="") as fh:
            old = fh.read()
    if old != text:
        with open(full, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        print("wrote", path)


def main():
    a = amounts()
    write("tests/amounts.json", dump(
        "UAE dirham amounts in English and Arabic words, as written on a cheque. "
        "Generated by tools/make_vectors.py from the Python library; the JavaScript "
        "library must give the same. The Arabic has not yet been reviewed by a native "
        "speaker. Source: Taza (https://taza.ae), dubai-rent-cheques", a))
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["amount_aed", "fils", "category", "english", "arabic", "arabic_mia_spelling"])
    for c in a:
        w.writerow(["%d.%02d" % divmod(c["fils"], 100), c["fils"], " ".join(c["tags"]),
                    c["en"], c["ar"], c["ar_mia"]])
    write("tests/amounts-words.csv", buf.getvalue())
    s = schedules()
    write("tests/schedules.json", dump(
        "Rent cheque schedules with their CSV and calendar exports. Generated by "
        "tools/make_vectors.py. Source: Taza (https://taza.ae), dubai-rent-cheques", s))


if __name__ == "__main__":
    main()
