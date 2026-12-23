<!--hf-->
<p align="center"><a href="https://github.com/taza-ae/dubai-rent-cheques"><img src="img/cover.png" alt="Dubai rent cheques: dates, amounts and words in English and Arabic. By Taza." width="100%"></a></p>

[![DOI](https://zenodo.org/badge/DOI/{{DOI}}.svg)](https://doi.org/{{DOI}})
<!--/hf-->

# UAE dirham amounts in English and Arabic words

**{{ROWS:tests/amounts-words.csv}} amounts written as on a UAE cheque, in English and in Arabic («فقط ... لا غير»),
each tagged with the grammar rule it tests:** every whole dirham from 0 to 1,000, every fils amount, and a wide
sample up to 999,999,999,999.99. Use it to check a number-to-words library before it writes amounts on invoices or
cheques.

**[Map of Dubai home prices and rents](https://taza.ae/)** · [GitHub]({{GITHUB_URL}}) (Python and JavaScript libraries, browser page, sources) ·
[DOI {{DOI}}](https://doi.org/{{DOI}}) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/dubai-rent-cheques)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/dubai-rent-cheques)<!--/kaggle-->

## This edition

Synced from GitHub release [{{REF}}]({{RELEASE_URL}}).

## Files

| File | What it holds |
|---|---|
| `amounts-words.csv` | `amount_aed`, `fils`, `category` (the rule: dual, 3-10-plural, 11-99-accusative, ends-1-2-after-100, thousands-dual…), `english`, `arabic`, `arabic_mia_spelling` |
| `golden.json` | 36 hand-written cases, each with its rule and grammar sources; 17 also list the wrong forms other tools print |
| `ARABIC-REVIEW.md` | The choices a native speaker should check |
| `SOURCES.md` | Grammar references and UAE official usage behind every rule |

## Method and limits

Written by the libraries in the GitHub repository, which give identical output in Python and JavaScript. Rules from
Arabic grammar references and UAE official usage (see `SOURCES.md`): number-noun gender polarity, the dual in
construct (ألفا درهم), plural after 3–10, accusative after 11–99, «مائة ألف وألف» for 101,000. **The Arabic has not
yet been reviewed by a native speaker.**

## Credit

`{{CREDIT}}` · MIT licence.

To cite: Taza, "dubai-rent-cheques: Dubai rent cheque dates, amounts and words in English and Arabic",
{{GITHUB_URL}}, doi:{{DOI}}.

```bibtex
@misc{taza_dubai_rent_cheques,
  author       = {{Taza}},
  title        = {dubai-rent-cheques: Dubai rent cheque dates, amounts and words in English and Arabic},
  year         = {2026},
  howpublished = {\url{https://github.com/taza-ae/dubai-rent-cheques}},
  doi          = {{{DOI}}},
  note         = {Source: Taza (https://taza.ae), dubai-rent-cheques}
}
```
