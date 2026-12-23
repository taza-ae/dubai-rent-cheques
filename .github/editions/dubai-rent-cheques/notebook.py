# %% [markdown]
# # Dirham amounts in Arabic words: starter
#
# 3,360 UAE dirham amounts written in words in English and Arabic, as on a rent cheque, each tagged with the Arabic
# grammar rule it tests (dual, 3 to 10, 11 to 99, round hundreds and thousands, 101 and 1,001, fils). Made by
# [Taza](https://taza.ae/) to check number-to-words libraries.
#
# **The Arabic has not yet been read by a native speaker.** The open questions are in `ARABIC-REVIEW.md`.
#
# GitHub, with the Python and JavaScript code and an in-browser tool:
# [taza-ae/dubai-rent-cheques](https://github.com/taza-ae/dubai-rent-cheques) · Rents across Dubai: [taza.ae](https://taza.ae/dubai/)

# %%
import glob
import json

import pandas as pd

RELEASE = "https://raw.githubusercontent.com/taza-ae/dubai-rent-cheques/v1.0.0/tests/"
CREDIT = "Source: Taza (https://taza.ae), dubai-rent-cheques"


def path(name):
    """Find a file of the dataset on Kaggle; elsewhere read it from the GitHub release."""
    hits = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    return hits[0] if hits else RELEASE + name


amounts = pd.read_csv(path("amounts-words.csv"), dtype={"amount_aed": str})
amounts.head()

# %% [markdown]
# ## Which rules are tested, and how often

# %%
amounts.category.str.split().explode().value_counts()

# %% [markdown]
# ## One example of each rule

# %%
rules = amounts.assign(rule=amounts.category.str.split()).explode("rule")
rules.groupby("rule").first()[["amount_aed", "english", "arabic"]]

# %% [markdown]
# ## Checking your own library
#
# Write a function that turns fils into words and compare it with the file. Below, a deliberately wrong one shows what
# a report looks like: it uses «مائتان» and «ألفان» before the noun, a mistake common in cheque-writing tools (the
# dual drops its final nun in construct: «مائتا درهم», «ألفا درهم»).

# %%
def broken(arabic):
    return arabic.replace("مائتا ", "مائتان ").replace("ألفا ", "ألفان ")


check = amounts.assign(theirs=amounts.arabic.map(broken))
wrong = check[check.theirs != check.arabic]
print(f"{len(wrong)} of {len(check)} amounts differ")
wrong[["amount_aed", "category", "arabic", "theirs"]].head(10)

# %% [markdown]
# ## Hand-written cases with sources
#
# `golden.json` holds 36 amounts written by hand, each with its rule and the grammar sources; 17 also list the wrong forms they rule out.

# %%
golden = json.load(open(path("golden.json"), encoding="utf-8"))
cases = golden["cases"] if isinstance(golden, dict) else golden
pd.DataFrame(cases).head(10)

# %% [markdown]
# Credit: Taza (https://taza.ae), dubai-rent-cheques. Code MIT, see the GitHub repository.
