"""Draw the two figures in figures/ from the library itself (CC BY 4.0, Taza).

    python tools/make_figures.py
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "python"))
import rent_cheques as rc  # noqa: E402
from rent_cheques.words import NOUNS  # noqa: E402

STYLE = """<style>
.bg{fill:#ffffff}.ink{fill:#12233a}.mut{fill:#5a6b7e}.grid{stroke:#dde4ec}.base{stroke:#9fb1c3}
.t{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
.ar{font-family:"Geeza Pro","Noto Naskh Arabic","Segoe UI",Tahoma,sans-serif}
.c1{fill:#10305a}.c2{fill:#0d7f86}.c3{fill:#7fd6c2}.c4{fill:#e8b64a}.c5{fill:#ef5a2a}.c6{fill:#b9c6d3}
.lt{fill:#ffffff}.dk{fill:#12233a}
@media (prefers-color-scheme:dark){.bg{fill:#0b1a2c}.ink{fill:#e7eef5}.mut{fill:#9fb1c3}.grid{stroke:#2a3d52}
.base{stroke:#5a6b7e}.c1{fill:#5d8fd0}.c6{fill:#3a5068}}
</style>"""


def write(name, svg):
    path = os.path.join(ROOT, "figures", name)
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old != svg:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg)
        print("wrote", path)


def cheque_dates():
    W, H = 900, 500
    left, right, top = 150, 40, 96
    row = 56
    counts = [1, 2, 3, 4, 6, 12]
    span = W - left - right
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
           f'aria-labelledby="t d">', STYLE,
           '<title id="t">One year of rent of AED 120,000 paid in 1, 2, 3, 4, 6 or 12 cheques</title>',
           '<desc id="d">Each row is one way to split the rent. Each dot is a cheque, placed at the start of the '
           'months it pays for; its size and label show the amount. All amounts add up to AED 120,000.</desc>',
           f'<rect class="bg" width="{W}" height="{H}"/>',
           '<text class="t ink" x="24" y="38" font-size="22" font-weight="700">One year of rent, AED 120,000, in 1 to 12 cheques</text>',
           '<text class="t mut" x="24" y="62" font-size="14">Each dot is a cheque at the start of the months it pays for. The amounts add up exactly.</text>']
    for m in range(13):
        x = left + span * m / 12
        out.append(f'<line class="grid" x1="{x:.1f}" y1="{top - 10}" x2="{x:.1f}" y2="{top + row * len(counts) - 14}" stroke-width="1"/>')
        if m < 12:
            out.append(f'<text class="t mut" x="{x + span / 24:.1f}" y="{top + row * len(counts) + 8}" font-size="12" '
                       f'text-anchor="middle">{m + 1}</text>')
    out.append(f'<text class="t mut" x="{left + span / 2:.1f}" y="{top + row * len(counts) + 30}" font-size="13" '
               'text-anchor="middle">Month of the tenancy</text>')
    for i, n in enumerate(counts):
        y = top + row * i + 18
        res = rc.schedule("120000", "2027-01-01", n)
        out.append(f'<text class="t ink" x="{left - 18}" y="{y + 5}" font-size="15" font-weight="600" text-anchor="end">'
                   f'{n} cheque{"s" if n > 1 else ""}</text>')
        out.append(f'<line class="base" x1="{left}" y1="{y}" x2="{left + span}" y2="{y}" stroke-width="1.5"/>')
        for r in res["rows"]:
            month = int(r["date"][5:7]) - 1
            x = left + span * month / 12
            amount = r["amount_fils"] / 100
            rad = 4 + 14 * (amount / 120000) ** 0.5
            out.append(f'<circle class="c2" cx="{x:.1f}" cy="{y}" r="{rad:.1f}"/>')
            if n <= 6 or r["no"] == 1:
                label = f"{amount / 1000:g}k"
                out.append(f'<text class="t ink" x="{x + rad + 5:.1f}" y="{y - 6}" font-size="12">{label}</text>')
    out.append(f'<text class="t mut" x="24" y="{H - 16}" font-size="12">Source: Taza (https://taza.ae), '
               'dubai-rent-cheques. CC BY 4.0. Computed with the library in this repository.</text>')
    out.append('</svg>')
    return "\n".join(out) + "\n"


def noun_form(n):
    r = n % 100
    if n == 1:
        return 1, NOUNS["dirham"]["sing"] + " واحد"
    if n == 2:
        return 2, NOUNS["dirham"]["dual"]
    if r == 0:
        return 5, NOUNS["dirham"]["sing"]
    if r <= 2:
        return 6, "+ و" + (NOUNS["dirham"]["sing"] if r == 1 else NOUNS["dirham"]["dual"])
    if r <= 10:
        return 3, NOUNS["dirham"]["plural"]
    return 4, NOUNS["dirham"]["acc"]


def noun_forms():
    W, H = 900, 690
    cols, cell, gap = 15, 50, 4
    x0, y0 = 24, 92
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
           f'aria-labelledby="t d">', STYLE,
           '<title id="t">The form of the word dirham after each number from 1 to 120 in Arabic</title>',
           '<desc id="d">1: dirham with the adjective one. 2: the dual. 3 to 10: the plural. 11 to 99: the singular '
           'accusative. 100: the singular genitive. 101 and 102: one hundred dirhams plus one or two dirhams. '
           '103 to 110 and 111 to 120 repeat the plural and accusative pattern.</desc>',
           f'<rect class="bg" width="{W}" height="{H}"/>',
           '<text class="t ink" x="24" y="38" font-size="22" font-weight="700">After which number does "dirham" take which form?</text>',
           '<text class="t mut" x="24" y="62" font-size="14">Arabic amounts in words: the last two digits decide the form of the noun.</text>']
    for n in range(1, 121):
        i = n - 1
        x = x0 + (i % cols) * (cell + gap)
        y = y0 + (i // cols) * (cell + gap)
        k, _ = noun_form(n)
        text_class = "lt" if k in (1, 2, 5) else "dk"
        out.append(f'<rect class="c{k}" x="{x}" y="{y}" width="{cell}" height="{cell}" rx="6"/>')
        out.append(f'<text class="t {text_class}" x="{x + cell / 2}" y="{y + cell / 2 + 5}" font-size="14" '
                   f'font-weight="600" text-anchor="middle">{n}</text>')
    legend = [
        (1, "1", "درهم واحد", "noun, then واحد"),
        (2, "2", "درهمان", "the dual alone"),
        (3, "3–10", "ثلاثة دراهم", "plural, genitive"),
        (4, "11–99", "أحد عشر درهماً", "singular, accusative"),
        (5, "100, 1000 …", "مائة درهم", "singular, genitive"),
        (6, "101, 102", "مائة درهم ودرهم", "round part, then one more"),
    ]
    lx, ly = 24, y0 + 8 * (cell + gap) + 30
    for j, (k, rng, ar, en) in enumerate(legend):
        x = lx + (j % 3) * 290
        y = ly + (j // 3) * 52
        out.append(f'<rect class="c{k}" x="{x}" y="{y - 14}" width="18" height="18" rx="4"/>')
        out.append(f'<text class="t ink" x="{x + 26}" y="{y}" font-size="14" font-weight="700">{rng}</text>')
        out.append(f'<text class="ar ink" x="{x + 140}" y="{y + 1}" font-size="17">{ar}</text>')
        out.append(f'<text class="t mut" x="{x + 26}" y="{y + 20}" font-size="12">{en}</text>')
    out.append(f'<text class="t mut" x="24" y="{H - 16}" font-size="12">Source: Taza (https://taza.ae), '
               'dubai-rent-cheques. CC BY 4.0. Not yet reviewed by a native speaker.</text>')
    out.append('</svg>')
    return "\n".join(out) + "\n"


write("cheque-dates.svg", cheque_dates())
write("arabic-noun-forms.svg", noun_forms())
