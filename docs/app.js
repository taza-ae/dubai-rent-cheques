// The page: reads the form, calls the library (copied into js/), draws the result.
// Nothing is sent anywhere; settings live only in the address after "#".
import * as rc from "./js/index.js";

const $ = (id) => document.getElementById(id);
const COUNTS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];
let cheques = 4;
let last = null;

function radio(name) {
  return document.querySelector(`input[name=${name}]:checked`).value;
}
function setRadio(name, value) {
  const el = document.querySelector(`input[name=${name}][value="${value}"]`);
  if (el) el.checked = true;
}

function defaultStart() {
  const d = new Date();
  let y = d.getFullYear();
  let m = d.getMonth() + 2;
  if (m > 12) { m -= 12; y += 1; }
  return `${y}-${String(m).padStart(2, "0")}-01`;
}

function esc(s) {
  return String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}

function niceDate(iso) {
  const [y, m, d] = iso.split("-").map(Number);
  const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  return `${d} ${months[m - 1]} ${y}`;
}

function wordsBlock(en, ar) {
  return `<div class="words">
   <div class="w"><p>${esc(en)}</p><button class="copy" type="button" data-copy="${esc(en)}" aria-label="Copy the English words">Copy</button></div>
   <div class="w"><p lang="ar" dir="rtl">${esc(ar)}</p><button class="copy" type="button" data-copy="${esc(ar)}" aria-label="Copy the Arabic words">نسخ</button></div>
  </div>`;
}

function rowHtml(r, n) {
  const title = r.kind === "deposit" ? "Security deposit" : `Cheque ${r.no} of ${n}`;
  const moved = r.moved_from ? `<div class="moved">Moved from ${niceDate(r.moved_from)} (weekend)</div>` : "";
  const covers = r.kind === "rent" ? `<div class="covers">Covers ${niceDate(r.covers_from)} to ${niceDate(r.covers_to)}</div>` : "";
  return `<li class="cheq"><div class="top"><span class="no">${title}</span><span class="amt">AED ${r.amount}</span></div>
   <div class="date">${niceDate(r.date)} <small>${r.weekday} · <span lang="ar">${r.weekday_ar}</span></small></div>${moved}
   ${wordsBlock(r.words_en, r.words_ar)}${covers}</li>`;
}

function options() {
  return {
    cheques,
    termMonths: Number($("term").value),
    rounding: radio("rounding"),
    wholeDirhams: $("whole").checked,
    monthEnd: radio("monthend"),
    weekend: radio("weekend"),
    weekendDays: $("wdays").value.split(",").map(Number),
    deposit: $("deposit").value.trim() || null,
    hundred: radio("hundred"),
    useAnd: $("useand").checked,
  };
}

function saveHash() {
  const o = options();
  const p = new URLSearchParams({
    rent: $("rent").value.trim(), start: $("start").value, n: o.cheques, term: o.termMonths, round: o.rounding,
    whole: o.wholeDirhams ? 1 : 0, me: o.monthEnd, we: o.weekend, wd: $("wdays").value, dep: $("deposit").value.trim(),
    h: o.hundred === "مئة" ? "mia" : "maa", and: o.useAnd ? 1 : 0,
  });
  history.replaceState(null, "", "#" + p.toString());
}

function loadHash() {
  if (!location.hash) return;
  const p = new URLSearchParams(location.hash.slice(1));
  if (p.has("rent")) $("rent").value = p.get("rent");
  if (p.has("start")) $("start").value = p.get("start");
  if (p.has("n") && COUNTS.includes(Number(p.get("n")))) cheques = Number(p.get("n"));
  if (p.has("term")) $("term").value = p.get("term");
  if (p.has("round")) setRadio("rounding", p.get("round"));
  if (p.has("whole")) $("whole").checked = p.get("whole") === "1";
  if (p.has("me")) setRadio("monthend", p.get("me"));
  if (p.has("we")) setRadio("weekend", p.get("we"));
  if (p.has("wd") && [...$("wdays").options].some((o) => o.value === p.get("wd"))) $("wdays").value = p.get("wd");
  if (p.has("dep")) $("deposit").value = p.get("dep");
  if (p.has("h")) setRadio("hundred", p.get("h") === "mia" ? "مئة" : "مائة");
  if (p.has("and")) $("useand").checked = p.get("and") === "1";
}

function drawCounts() {
  $("counts").innerHTML = COUNTS.map((n) =>
    `<button type="button" data-n="${n}" aria-pressed="${n === cheques}">${n}</button>`).join("");
}

function render() {
  drawCounts();
  try {
    const result = rc.schedule($("rent").value, $("start").value, options());
    last = result;
    const groups = [];
    for (const r of result.rows) {
      const g = groups.find((x) => x.fils === r.amount_fils);
      if (g) g.n += 1; else groups.push({ fils: r.amount_fils, amount: r.amount, n: 1 });
    }
    const sum = result.rows.reduce((a, r) => a + r.amount_fils, 0);
    $("summary").innerHTML = `<span><b>${groups.map((g) => `${g.n} × AED ${esc(g.amount)}`).join(" + ")}</b></span>
      <span>Rent AED ${result.rent}${result.deposit ? ` · with deposit AED ${result.total}` : ""}</span>
      <span class="okmark">${sum === result.rent_fils ? "✓ adds up to the fils" : "does not add up"}</span>
      <span class="hint">${niceDate(result.start)} to ${niceDate(result.end)}${result.spacing === "days" ? " · spaced by days, as " + result.cheques + " does not divide " + result.term_months + " months" : ""}</span>`;
    const rows = (result.deposit ? [result.deposit] : []).concat(result.rows);
    $("rows").innerHTML = rows.map((r) => rowHtml(r, result.cheques)).join("");
    saveHash();
  } catch (e) {
    last = null;
    $("summary").innerHTML = `<span class="err">${esc(e.message)}</span>`;
    $("rows").innerHTML = "";
  }
}

function renderWords() {
  try {
    const fils = rc.toFils($("amount").value);
    const o = { hundred: radio("hundred") };
    $("words-out").innerHTML = `<div><b>AED ${rc.formatAed(fils)}</b></div>` +
      wordsBlock(rc.wordsEn(fils, { useAnd: $("useand").checked }), rc.wordsAr(fils, o));
  } catch (e) {
    $("words-out").innerHTML = `<span class="err">${esc(e.message)}</span>`;
  }
}

function download(name, text, type) {
  const url = URL.createObjectURL(new Blob([text], { type }));
  const a = document.createElement("a");
  a.href = url;
  a.download = name;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 2000);
}

function stampNow() {
  return new Date().toISOString().replace(/[-:]/g, "").slice(0, 15) + "Z";
}

async function copy(text, btn) {
  try {
    await navigator.clipboard.writeText(text);
  } catch {
    const t = document.createElement("textarea");
    t.value = text;
    document.body.appendChild(t);
    t.select();
    document.execCommand("copy");
    t.remove();
  }
  if (btn) {
    const old = btn.textContent;
    btn.textContent = "✓";
    setTimeout(() => { btn.textContent = old; }, 1200);
  }
}

function asText(result) {
  const rows = (result.deposit ? [result.deposit] : []).concat(result.rows);
  return rows.map((r) => `${r.kind === "deposit" ? "Deposit" : `Cheque ${r.no}/${result.cheques}`}: ${r.date} (${r.weekday}) AED ${r.amount}\n${r.words_en}\n${r.words_ar}`).join("\n\n") + "\n";
}

document.addEventListener("click", (ev) => {
  const n = ev.target.closest("[data-n]");
  if (n) { cheques = Number(n.dataset.n); render(); return; }
  const c = ev.target.closest("[data-copy]");
  if (c) copy(c.dataset.copy, c);
});
$("dl-csv").addEventListener("click", () => last && download("rent-cheques.csv", rc.toCsv(last), "text/csv;charset=utf-8"));
$("dl-ics").addEventListener("click", () => last && download("rent-cheques.ics", rc.toIcs(last, stampNow()), "text/calendar;charset=utf-8"));
$("copy-all").addEventListener("click", (e) => last && copy(asText(last), e.currentTarget));
$("share").addEventListener("click", (e) => { saveHash(); copy(location.href, e.currentTarget); });
for (const el of document.querySelectorAll("main input, main select")) {
  if (el.id === "amount") el.addEventListener("input", renderWords);
  else el.addEventListener(el.type === "radio" || el.type === "checkbox" || el.tagName === "SELECT" ? "change" : "input", () => { render(); renderWords(); });
}

$("start").value = defaultStart();
loadHash();
render();
renderWords();
