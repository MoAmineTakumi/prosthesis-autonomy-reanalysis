import pandas as pd

data = pd.read_csv("data/private/clean.csv")

ITEMS = [
    ("General", "Male", "sex", "Male", 75, 3),
    ("General", "Urban residence", "residence", "Urban", 65, 5),
    ("General", "Married", "marital_status", "Married", 60, 6),
    ("General", "Prosthesis for more than 2 years", "prosthesis_duration", "More than 2 years", 45, 8),
    ("General", "Prosthesis for 1 year", "prosthesis_duration", "1 year", 40, 8),
    ("General", "Prosthesis for 6 months", "prosthesis_duration", "6 months", 15, 8),
    ("General", "Felt fully ready to return to social life", "prepared_for_prosthesis", "Yes, perfectly", 65, 9),
    ("Domestic", "Uses the toilet alone", "toilet", "Alone", 100, 10),
    ("Domestic", "Washes alone", "washing", "Alone", 100, 11),
    ("Domestic", "Does housework alone", "housework", "Alone", 75, 12),
    ("Domestic", "Uses kitchen equipment", "kitchen_equipment", "Yes", 85, 13),
    ("Domestic", "Prepares meals alone", "meal_preparation", "Alone", 90, 14),
    ("Domestic", "Dresses alone", "dressing", "Alone", 100, 15),
    ("Domestic", "Uses stairs alone", "stairs", "Alone", 90, 16),
    ("Domestic", "Moves around indoors", "indoor_movement", "Yes", 85, 17),
    ("Domestic", "Has fallen with the prosthesis", "fell_with_prosthesis", "Yes", 60, 18),
    ("Domestic", "Gets up alone after a fall (fallers only)", "get_up_alone_after_fall", "Yes", 70, 19),
    ("Domestic", "Picks up objects from the floor", "pick_up_objects", "Yes", 85, 20),
    ("Outside the home", "Shops alone", "shopping", "Alone", 80, 21),
    ("Outside the home", "Walks outside without help", "walk_outside", "Without help", 75, 22),
    ("Outside the home", "Walks less than 1 km a day", "daily_walk_distance", "Less than 1 km", 25, 23),
    ("Outside the home", "Walks 1 to 2 km a day", "daily_walk_distance", "1 to 2 km", 55, 23),
    ("Outside the home", "Walks more than 2 km a day", "daily_walk_distance", "More than 2 km", 20, 23),
    ("Outside the home", "Walks without stopping", "walk_continuous", "Continuous", 70, 24),
    ("Outside the home", "Walking speed and quality fit daily tasks", "walk_speed_quality_adapted", "Yes", 70, 25),
    ("Outside the home", "Able to drive", "drives", "Yes", 45, 26),
    ("Outside the home", "Uses public transport without help", "public_transport", "Without help", 80, 28),
    ("Outside the home", "Working", "working", "Yes", 40, 29),
    ("Outside the home", "Works standing (workers only)", "work_position", "Standing", 37.5, 31),
    ("Outside the home", "Works sitting (workers only)", "work_position", "Sitting", 37.5, 31),
    ("Outside the home", "Works in both positions (workers only)", "work_position", "Both", 25, 31),
    ("Outside the home", "Works 8 hours a day (workers only)", "work_hours", "8 h", 50, 32),
    ("Leisure", "Had hobbies before amputation", "hobbies_before_amputation", "Yes", 50, 33),
    ("Leisure", "Has hobbies with the prosthesis", "hobbies_after_prosthesis", "Yes", 5, 35),
    ("Leisure", "Can travel alone", "travel_alone", "Yes", 90, 36),
]

rows = []
for theme, label, column, answer, thesis_percent, figure in ITEMS:
    answers = data[column].dropna()          
    x = int((answers == answer).sum())       
    n = len(answers)                         
    percent = 100 * x / n
    rows.append([theme, label, f"Fig. {figure}", x, n, thesis_percent,
                 round(percent, 1), round(percent - thesis_percent, 1)])

table = pd.DataFrame(rows, columns=["theme", "item", "thesis_source", "x", "n",
                                    "thesis_percent", "recomputed_percent", "difference"])

def percent_of(label):
    row = table[table["item"] == label].iloc[0]
    return 100 * row["x"] / row["n"]

mean_age = data["age"].mean()

domestic = table[table["theme"] == "Domestic"]
fall = "Has fallen with the prosthesis"
others = [percent_of(i) for i in domestic["item"] if i != fall]     

mean_11_published = domestic["thesis_percent"].mean()
mean_11 = (sum(others) + percent_of(fall)) / 11
mean_10_no_fall_item = sum(others) / 10

leisure_mean = (percent_of("Has hobbies with the prosthesis") + percent_of("Can travel alone")) / 2

seven = ["Shops alone", "Walks outside without help", "Walks without stopping",
         "Walking speed and quality fit daily tasks", "Able to drive",
         "Uses public transport without help", "Working"]
outside_mean_7 = sum(percent_of(i) for i in seven) / 7

summary = pd.DataFrame([
    ["Mean age (years)", "p. 34 text", 52, mean_age, "Thesis text is wrong: its own Figure 4 also gives 55.8"],
    ["Domestic score: published percentages, 11 items", "Abstract", 85.45, mean_11_published, "Reproduces the thesis"],
    ["Domestic score: recomputed, 11 items", "Abstract", 85.45, mean_11, "'Gets up after a fall' is 66.7%, not 70%"],
    ["Domestic score: recomputed, fall item removed (10 items)", "Abstract", 85.45, mean_10_no_fall_item, "Having fallen is not autonomy"],
    ["Outside-the-home score: 7 yes/no items", "Abstract", 62.77, outside_mean_7, "Not reproduced: the thesis does not say which items it used"],
    ["Leisure score: 2 items", "Abstract", 47.5, leisure_mean, "Mean of two very different items (5% and 90%)"],
], columns=["measure", "thesis_source", "thesis_value", "recomputed_value", "note"])
summary["recomputed_value"] = summary["recomputed_value"].round(2)
summary["difference"] = (summary["recomputed_value"] - summary["thesis_value"]).round(2)

table.to_csv("results/thesis_comparison_items.csv", index=False)
summary.to_csv("results/thesis_comparison_summary.csv", index=False)

print(table.drop(columns="theme").to_string(index=False))
print("\nItems that differ from the thesis:", (table["difference"] != 0).sum(), "of", len(table))
print("\n", summary.to_string(index=False))
