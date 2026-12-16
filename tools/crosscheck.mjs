// Feeds many random inputs to the JavaScript library and prints its answers
// as JSON lines; tools/crosscheck.py recomputes each in Python and requires
// identical output.   node tools/crosscheck.mjs | python tools/crosscheck.py
import * as rc from "../js/src/index.js";

let seed = Number(process.argv[2] || 20261217);
const next = (m) => {
  seed = (seed * 48271) % 2147483647;
  return seed % m;
};
const out = [];
for (let i = 0; i < 20000; i++) {
  const digits = 1 + next(14);
  let fils = 0;
  for (let k = 0; k < digits; k++) fils = fils * 10 + next(10);
  out.push({ t: "a", fils, en: rc.wordsEn(fils), ar: rc.wordsAr(fils), ar2: rc.wordsAr(fils, { hundred: "مئة" }) });
}
const pick = (xs) => xs[next(xs.length)];
for (let i = 0; i < 3000; i++) {
  const y = 1990 + next(150);
  const m = 1 + next(12);
  const d = 1 + next(31);
  const start = `${y}-${String(m).padStart(2, "0")}-${String(Math.min(d, 28 + next(4))).padStart(2, "0")}`;
  const input = {
    rent: String(1000 + next(900000)) + (next(3) ? "" : "." + String(next(100)).padStart(2, "0")),
    start,
    cheques: 1 + next(12),
    term_months: pick([12, 12, 12, 6, 24, 1 + next(24)]),
    rounding: pick(["first", "last"]),
    whole_dirhams: next(4) > 0,
    month_end: pick(["clamp", "keep"]),
    weekend: pick(["keep", "next", "previous"]),
    weekend_days: pick([[6, 7], [5, 6], [5, 6, 7], [7]]),
  };
  if (next(2)) input.deposit = String(next(50000));
  const opts = {
    cheques: input.cheques, termMonths: input.term_months, rounding: input.rounding,
    wholeDirhams: input.whole_dirhams, monthEnd: input.month_end, weekend: input.weekend,
    weekendDays: input.weekend_days, deposit: input.deposit ?? null,
  };
  let result;
  try {
    result = rc.schedule(input.rent, input.start, opts);
  } catch (e) {
    out.push({ t: "s", input, error: e.name });
    continue;
  }
  out.push({ t: "s", input, result, csv: rc.toCsv(result), ics: rc.toIcs(result, "20270101T090000Z") });
}
process.stdout.write(out.map((o) => JSON.stringify(o)).join("\n") + "\n");
