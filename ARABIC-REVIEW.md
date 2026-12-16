# Arabic: what a native speaker should check

The Arabic amounts in this repository follow the grammar references in [`SOURCES.md`](SOURCES.md) but have **not
yet been reviewed by a native speaker**. Below are the cases where references disagree or where we made a choice.
Every amount is shown exactly as the library writes it today. Please reply in an issue or to info@taza.ae with the
case number and the form you would write on a cheque; we will change the code, the tests and this note, and record
who reviewed it (with permission).

General choices to confirm:

- The whole amount is in the nominative (رفع) after «فقط», largest part first, closed by «لا غير». Every tool and UAE
  document we found does this; we found no grammar text on the case after «فقط».
- Tanween is written on the alif: «درهماً», as on Central Bank pages. «درهمًا» and bare «درهما» are also in use.
- Parts are joined with «و» attached to the next word, without a comma.
- Diacritics are not written, apart from the tanween.

## 1. Compounds ending in 1 or 2 after a round part

We write the round part with its noun, then one or two more dirhams (as in «ألف ليلة وليلة»), following the rule that 1 and 2 are not used as counting words before a noun (S1). Alternatives seen: «مائة ودرهم واحد» (tafqit.com), «مائة وواحد درهم» (num2words-style code). Which should a UAE cheque use?

| AED | The library writes |
|---|---|
| 101.00 | فقط مائة درهم ودرهم لا غير |
| 102.00 | فقط مائة درهم ودرهمان لا غير |
| 1,001.00 | فقط ألف درهم ودرهم لا غير |
| 1,002.00 | فقط ألف درهم ودرهمان لا غير |
| 2,001.00 | فقط ألفا درهم ودرهم لا غير |
| 2,002.00 | فقط ألفا درهم ودرهمان لا غير |
| 100,101.00 | فقط مائة ألف ومائة درهم ودرهم لا غير |
| 1,000,001.00 | فقط مليون درهم ودرهم لا غير |

## 2. Scale words counted by 101–102, 201–202 …

«مائة ألف وألف» avoids «مائة وألف», which reads as 1,100 (S6). Is «مائة ألف وألفا درهم» right for 102,000 dirhams?

| AED | The library writes |
|---|---|
| 101,000.00 | فقط مائة ألف وألف درهم لا غير |
| 102,000.00 | فقط مائة ألف وألفا درهم لا غير |
| 201,000.00 | فقط مائتا ألف وألف درهم لا غير |
| 1,101,000.00 | فقط مليون ومائة ألف وألف درهم لا غير |
| 101,000,000.00 | فقط مائة مليون ومليون درهم لا غير |

## 3. Duals in construct before the noun

We drop the nun before the noun (مائتا درهم، ألفا درهم، مليونا درهم), as UAE legislation does (S7). Is «ألف ومائتا درهم» for 1,200 natural, or would a reader expect «ألف ومائتان درهم»?

| AED | The library writes |
|---|---|
| 200.00 | فقط مائتا درهم لا غير |
| 2,000.00 | فقط ألفا درهم لا غير |
| 2,000,000.00 | فقط مليونا درهم لا غير |
| 200,000.00 | فقط مائتا ألف درهم لا غير |
| 1,200.00 | فقط ألف ومائتا درهم لا غير |
| 2,200.00 | فقط ألفان ومائتا درهم لا غير |
| 2,000,000,000.00 | فقط مليارا درهم لا غير |

## 4. ألف, مليون after 11–99 when the currency follows

No tanween when the noun follows (أحد عشر ألف درهم), tanween when و follows (اثنا عشر ألفاً وخمسمائة درهم).

| AED | The library writes |
|---|---|
| 11,000.00 | فقط أحد عشر ألف درهم لا غير |
| 12,000.00 | فقط اثنا عشر ألف درهم لا غير |
| 25,000.00 | فقط خمسة وعشرون ألف درهم لا غير |
| 99,000.00 | فقط تسعة وتسعون ألف درهم لا غير |
| 11,000,000.00 | فقط أحد عشر مليون درهم لا غير |
| 12,500.00 | فقط اثنا عشر ألفاً وخمسمائة درهم لا غير |

## 5. Fils

Plural فلوس after 3–10, as the Central Bank writes it; the classical plural for 3–10 is أفلس (Lisan al-Arab). And is «درهم واحد وفلس واحد» for 1.01 right?

| AED | The library writes |
|---|---|
| 0.01 | فقط فلس واحد لا غير |
| 0.02 | فقط فلسان لا غير |
| 0.03 | فقط ثلاثة فلوس لا غير |
| 0.10 | فقط عشرة فلوس لا غير |
| 0.11 | فقط أحد عشر فلساً لا غير |
| 0.50 | فقط خمسون فلساً لا غير |
| 1.01 | فقط درهم واحد وفلس واحد لا غير |
| 2.02 | فقط درهمان وفلسان لا غير |
| 1,500.05 | فقط ألف وخمسمائة درهم وخمسة فلوس لا غير |

## 6. Zero and very large amounts

«صفر درهم» for zero; «مليار» for 10⁹ (some UAE texts use «بليون»).

| AED | The library writes |
|---|---|
| 0.00 | فقط صفر درهم لا غير |
| 1,000,000,000.00 | فقط مليار درهم لا غير |
| 2,000,000,000.00 | فقط مليارا درهم لا غير |
| 999,999,999,999.99 | فقط تسعمائة وتسعة وتسعون ملياراً وتسعمائة وتسعة وتسعون مليوناً وتسعمائة وتسعة وتسعون ألفاً وتسعمائة وتسعة وتسعون درهماً وتسعة وتسعون فلساً لا غير |

## 7. Hundreds and spelling

Joined «ثلاثمائة … ثمانمائة» with «مائة» by default; `hundred="مئة"` gives «ثلاثمئة». Split «ثلاث مئة» (Cairo Academy) is not offered.

| AED | The library writes |
|---|---|
| 300.00 | فقط ثلاثمائة درهم لا غير |
| 800.00 | فقط ثمانمائة درهم لا غير |
| 900.00 | فقط تسعمائة درهم لا غير |
| 1,900.00 | فقط ألف وتسعمائة درهم لا غير |

## Reviewed by

Nobody yet.
