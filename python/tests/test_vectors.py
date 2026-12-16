"""Every case in tests/*.json must come out the same from the Python library."""
import json
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "python"))

import rent_cheques as rc  # noqa: E402


def load(name):
    with open(os.path.join(ROOT, "tests", name), encoding="utf-8") as fh:
        return json.load(fh)


class Vectors(unittest.TestCase):
    def test_amounts(self):
        cases = load("amounts.json")["cases"]
        self.assertGreater(len(cases), 3000)
        for c in cases:
            f = c["fils"]
            self.assertEqual(rc.format_aed(f), c["amount"])
            self.assertEqual(rc.words_en(f), c["en"])
            self.assertEqual(rc.words_en(f, use_and=False), c["en_no_and"])
            self.assertEqual(rc.words_en(f, case="title"), c["en_title"])
            self.assertEqual(rc.words_ar(f), c["ar"])
            self.assertEqual(rc.words_ar(f, hundred="مئة"), c["ar_mia"])
            self.assertEqual(rc.number_en(f // 100), c["number_en"])
            self.assertEqual(rc.number_ar(f // 100), c["number_ar"])
            self.assertEqual(rc.to_fils(c["amount"]), f)

    def test_schedules(self):
        for c in load("schedules.json")["cases"]:
            inp = dict(c["input"])
            rent, start = inp.pop("rent"), inp.pop("start")
            result = rc.schedule(rent, start, **inp)
            self.assertEqual(result, c["result"], inp)
            self.assertEqual(rc.to_csv(result), c["csv"])
            self.assertEqual(rc.to_ics(result, "20270101T090000Z"), c["ics"])

    def test_golden(self):
        for c in load("golden.json")["cases"]:
            opts = c.get("options", {})
            if "ar" in c:
                self.assertEqual(rc.words_ar(c["fils"], **opts), c["ar"], c.get("note"))
            if "en" in c:
                self.assertEqual(rc.words_en(c["fils"]), c["en"], c.get("note"))
            for wrong in c.get("wrong", []):
                self.assertNotEqual(rc.words_ar(c["fils"], **opts), wrong)

    def test_known_wrong_patterns(self):
        # forms seen in other tools that are never right (see SOURCES.md)
        bad = ["مائتان درهم", "مئتان درهم", "ألفان درهم", "مليونان درهم", "ألفاً درهم", "مليوناً درهم",
               "مائتان ألف", "مئتان ألف", "واحد ألف", "واحد مائة", "اثنان درهم", "  ", "و ", " و و",
               "ثمانيمائة", "عشر دراهم", "ثلاث دراهم"]
        for c in load("amounts.json")["cases"]:
            for text in (c["ar"], c["ar_mia"]):
                self.assertTrue(text.startswith("فقط ") and text.endswith(" لا غير"))
                for b in bad:
                    self.assertNotIn(b, text, (c["fils"], b))
            self.assertNotIn("  ", c["en"])

    def test_bad_input(self):
        for bad in ["", "abc", "1,00", "1.234", "-5", "1e5", "12,34,567", 1.5, -1, None,
                    "1000000000000", True]:
            with self.assertRaises(rc.AmountError, msg=repr(bad)):
                rc.to_fils(bad)
        with self.assertRaises(rc.ScheduleError):
            rc.schedule("1000", "2027-02-30")
        with self.assertRaises(rc.ScheduleError):
            rc.schedule("1000", "2027-01-01", cheques=13)
        with self.assertRaises(rc.ScheduleError):
            rc.schedule("1000", "2027-01-01", cheques=0)
        with self.assertRaises(rc.AmountError):
            rc.schedule("0", "2027-01-01")
        with self.assertRaises(rc.ScheduleError):
            rc.schedule("1000", "2027-01-01", weekend_days=range(1, 8))
        with self.assertRaises(rc.ScheduleError):
            rc.to_ics(rc.schedule("1000", "2027-01-01"), "2027-01-01")
        with self.assertRaises(rc.AmountError):
            rc.words_ar(100, hundred="x")

    def test_amounts_add_up(self):
        rnd = random.Random(7)
        for _ in range(3000):
            fils = rnd.randrange(1, 10**12)
            n = rnd.randrange(1, 13)
            parts = rc.split_amount(fils, n, rnd.choice(["first", "last"]), rnd.random() < 0.5)
            self.assertEqual(sum(parts), fils)
            self.assertTrue(all(p >= 0 for p in parts))


if __name__ == "__main__":
    unittest.main()
