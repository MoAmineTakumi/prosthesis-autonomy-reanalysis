from math import sqrt

import pandas as pd
from statsmodels.stats.proportion import proportion_confint

Z = 1.959964  


def wilson(x, n):
    p = x / n
    bottom = 1 + Z**2 / n
    centre = (p + Z**2 / (2 * n)) / bottom
    half_width = Z * sqrt(p * (1 - p) / n + Z**2 / (4 * n**2)) / bottom
    return centre - half_width, centre + half_width


items = pd.read_csv("results/thesis_comparison_items.csv")

SKIP = ["Walks less than 1 km a day", "Walks 1 to 2 km a day", "Walks more than 2 km a day"]
main = items[(items["theme"] != "General")
             & ~items["item"].isin(SKIP)
             & ~items["item"].str.contains("workers only")].copy()

low, high = [], []
for x, n in zip(main["x"], main["n"]):
    by_hand = wilson(x, n)
    library = proportion_confint(x, n, alpha=0.05, method="wilson")
    assert abs(by_hand[0] - library[0]) < 1e-6 and abs(by_hand[1] - library[1]) < 1e-6
    low.append(library[0])
    high.append(library[1])

result = main[["theme", "item", "x", "n"]].copy()               
result["percent"] = (100 * main["x"] / main["n"]).round(1)
result["low_python"] = [round(100 * v, 4) for v in low]
result["high_python"] = [round(100 * v, 4) for v in high]
result.to_csv("results/wilson_python.csv", index=False)

print(result.round(1).to_string(index=False))
