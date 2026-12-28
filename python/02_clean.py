
import pandas as pd

data = pd.read_excel("data/private/pfedata.xlsx")
data = data.drop(columns="id")

for column in data.columns:
    if column != "age":
        data[column] = data[column].str.strip()

assert len(data) == 20, "We expect 20 patients"
assert data["age"].between(10, 110).all(), "An age looks impossible"
assert (data["amputation_level"].value_counts() == 5).all(), "We expect 5 per level"

data.to_csv("data/private/clean.csv", index=False)
print("Saved data/private/clean.csv with", len(data), "rows and", data.shape[1], "columns")
