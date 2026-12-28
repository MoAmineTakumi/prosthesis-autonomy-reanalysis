import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

BLUE, INK, GREY = "#257de0", "#191919", "#666666"
plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": GREY,
                     "xtick.color": GREY, "ytick.color": INK})

ci = pd.read_csv("results/wilson_python.csv").sort_values("percent")
labels = [f"{item}  ({x}/{n})" for item, x, n in zip(ci["item"], ci["x"], ci["n"])]

fig, ax = plt.subplots(figsize=(9, 7.6), layout="constrained")
ax.hlines(labels, ci["low_python"], ci["high_python"], color=BLUE, linewidth=2)
ax.plot(ci["percent"], labels, "o", color=BLUE, markersize=8,
        markeredgecolor="white", markeredgewidth=1.5)
ax.set_xlim(0, 101)
ax.set_xlabel("Percent of patients who answered (dot) and 95% Wilson interval (line)")
ax.set_title("With 20 patients, every percentage is uncertain", loc="left", fontweight="bold")
ax.grid(axis="x", color="#e6e6e6", linewidth=0.8)
ax.set_axisbelow(True)
ax.tick_params(length=0)
ax.spines[:].set_visible(False)
fig.savefig("results/fig1_wilson_intervals.png", dpi=200, facecolor="white")

levels = pd.read_csv("results/by_amputation_level.csv").set_index("item")
levels = levels.drop(columns="All (of 20)")
light_to_dark = LinearSegmentedColormap.from_list("blue", ["#f3f8fe", "#84b9f3", "#1b64be"])

fig, ax = plt.subplots(figsize=(9, 8), layout="constrained")
ax.pcolormesh(levels.values, cmap=light_to_dark, vmin=0, vmax=5, edgecolors="white", linewidth=2)
for r in range(levels.shape[0]):
    for c in range(levels.shape[1]):
        value = levels.iloc[r, c]
        ax.text(c + 0.5, r + 0.5, value, ha="center", va="center",
                color="white" if value >= 4 else INK)
ax.set_xticks([c + 0.5 for c in range(4)], [f"{name}\n(5 patients)" for name in levels.columns])
ax.set_yticks([r + 0.5 for r in range(len(levels))], levels.index)
ax.invert_yaxis()
ax.xaxis.tick_top()
ax.tick_params(length=0)
ax.spines[:].set_visible(False)
ax.set_title("Patients out of 5 giving each answer, by amputation level",
             loc="left", fontweight="bold", pad=14)
ax.set_xlabel("Warning: only 5 patients per group. One patient = 20 percentage points.\n"
              "Do not compare groups.", labelpad=10)
fig.savefig("results/fig2_by_amputation_level.png", dpi=200, facecolor="white")
print("Saved 2 charts in results/")
