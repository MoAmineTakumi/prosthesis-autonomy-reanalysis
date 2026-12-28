
import pandas as pd

data = pd.read_csv("data/private/clean.csv")
main = pd.read_csv("results/wilson_python.csv")

LEVELS = ["Foot", "Trans-tibial", "Knee disarticulation", "Trans-femoral"]

ITEMS = {
    "Uses the toilet alone": ("toilet", "Alone"),
    "Washes alone": ("washing", "Alone"),
    "Dresses alone": ("dressing", "Alone"),
    "Prepares meals alone": ("meal_preparation", "Alone"),
    "Uses stairs alone": ("stairs", "Alone"),
    "Uses kitchen equipment": ("kitchen_equipment", "Yes"),
    "Moves around indoors": ("indoor_movement", "Yes"),
    "Picks up objects from the floor": ("pick_up_objects", "Yes"),
    "Does housework alone": ("housework", "Alone"),
    "Has fallen with the prosthesis": ("fell_with_prosthesis", "Yes"),
    "Can travel alone": ("travel_alone", "Yes"),
    "Shops alone": ("shopping", "Alone"),
    "Uses public transport without help": ("public_transport", "Without help"),
    "Walks outside without help": ("walk_outside", "Without help"),
    "Walks without stopping": ("walk_continuous", "Continuous"),
    "Walking speed and quality fit daily tasks": ("walk_speed_quality_adapted", "Yes"),
    "Able to drive": ("drives", "Yes"),
    "Working": ("working", "Yes"),
}

rows = []
for label, (column, answer) in ITEMS.items():
    row = {"item": label}
    for level in LEVELS:
        group = data[data["amputation_level"] == level]
        row[level] = int((group[column] == answer).sum())
    row["All (of 20)"] = sum(row[level] for level in LEVELS)
    assert row["All (of 20)"] == main.loc[main["item"] == label, "x"].iloc[0]
    rows.append(row)

table = pd.DataFrame(rows)
table.to_csv("results/by_amputation_level.csv", index=False)
print("Number of patients out of 5 in each group (NOT percentages)")
print(table.to_string(index=False))
