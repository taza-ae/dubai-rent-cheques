// Every case in tests/amounts.json and tests/schedules.json must come out the
// same from the JavaScript library as from the Python one.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import * as rc from "../src/index.js";

const load = (name) => JSON.parse(readFileSync(new URL(`../../tests/${name}`, import.meta.url), "utf8"));

test("amounts.json: words, both languages, every case", () => {
  const { cases } = load("amounts.json");
  assert.ok(cases.length > 3000);
  for (const c of cases) {
    assert.equal(rc.formatAed(c.fils), c.amount);
    assert.equal(rc.wordsEn(c.fils), c.en, `en ${c.amount}`);
    assert.equal(rc.wordsEn(c.fils, { useAnd: false }), c.en_no_and, `en no and ${c.amount}`);
    assert.equal(rc.wordsEn(c.fils, { case: "title" }), c.en_title, `en title ${c.amount}`);
    assert.equal(rc.wordsAr(c.fils), c.ar, `ar ${c.amount}`);
    assert.equal(rc.wordsAr(c.fils, { hundred: "مئة" }), c.ar_mia, `ar mia ${c.amount}`);
    const d = (c.fils - (c.fils % 100)) / 100;
    assert.equal(rc.numberEn(d), c.number_en);
    assert.equal(rc.numberAr(d), c.number_ar);
    assert.equal(rc.toFils(c.amount), c.fils);
  }
});

test("schedules.json: rows, CSV and calendar", () => {
  const { cases } = load("schedules.json");
  for (const c of cases) {
    const { rent, start, ...kw } = c.input;
    const opts = {};
    const names = { term_months: "termMonths", whole_dirhams: "wholeDirhams", month_end: "monthEnd",
      weekend_days: "weekendDays", deposit_date: "depositDate", use_and: "useAnd" };
    for (const [k, v] of Object.entries(kw)) opts[names[k] || k] = v;
    const result = rc.schedule(rent, start, opts);
    assert.deepEqual(result, c.result, JSON.stringify(c.input));
    assert.equal(rc.toCsv(result), c.csv);
    assert.equal(rc.toIcs(result, "20270101T090000Z"), c.ics);
  }
});

test("golden.json: hand-checked cases with sources", () => {
  const { cases } = load("golden.json");
  for (const c of cases) {
    if (c.ar !== undefined) assert.equal(rc.wordsAr(c.fils, c.options || {}), c.ar, c.note || c.amount);
    if (c.en !== undefined) assert.equal(rc.wordsEn(c.fils), c.en, c.note || c.amount);
    for (const wrong of c.wrong || []) assert.notEqual(rc.wordsAr(c.fils, c.options || {}), wrong);
  }
});

test("bad input is refused", () => {
  for (const bad of ["", "abc", "1,00", "1.234", "-5", "1e5", "12,34,567", 1.5, -1, null, "1000000000000"]) {
    assert.throws(() => rc.toFils(bad), rc.AmountError, String(bad));
  }
  assert.throws(() => rc.schedule("1000", "2027-02-30"), rc.ScheduleError);
  assert.throws(() => rc.schedule("1000", "2027-01-01", { cheques: 13 }), rc.ScheduleError);
  assert.throws(() => rc.schedule("1000", "2027-01-01", { cheques: 0 }), rc.ScheduleError);
  assert.throws(() => rc.schedule("0", "2027-01-01"), rc.AmountError);
  assert.throws(() => rc.schedule("1000", "2027-01-01", { weekendDays: [1, 2, 3, 4, 5, 6, 7] }), rc.ScheduleError);
  assert.throws(() => rc.toIcs(rc.schedule("1000", "2027-01-01"), "2027-01-01"), rc.ScheduleError);
  assert.throws(() => rc.wordsAr(100, { hundred: "x" }), rc.AmountError);
});

test("amounts always add up", () => {
  let seed = 7;
  const next = () => (seed = (seed * 1103515245 + 12345) % 2147483648);
  for (let i = 0; i < 3000; i++) {
    const fils = next() * 37 + 1;
    const n = (next() % 12) + 1;
    const parts = rc.splitAmount(fils, n, next() % 2 ? "first" : "last", next() % 2 === 0);
    assert.equal(parts.reduce((a, b) => a + b, 0), fils);
    assert.ok(parts.every((p) => p >= 0));
  }
});
