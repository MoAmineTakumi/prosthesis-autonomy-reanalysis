import pandas as pd

RAW_FILE = "data/private/pfedata.xlsx"

data = pd.read_excel(RAW_FILE)

data = data.drop(columns="id")

print("Rows (patients):", len(data))
print("Columns:", len(data.columns))

overview = pd.DataFrame({
    "type": data.dtypes.astype(str),
    "blanks": data.isna().sum(),
    "different_values": data.nunique(),
})
print(overview.to_string())


follow_ups = {
    "get_up_alone_after_fall": "fell_with_prosthesis",
    "work_position": "working",
    "work_hours": "working",
    "hobby_type": "hobbies_before_amputation",
}
print("\nAre blanks explained by the question before?")
for follow_up, first_question in follow_ups.items():
    is_blank = data[follow_up].isna()
    said_no = data[first_question] == "No"
    print(f"  {follow_up}: {(is_blank == said_no).all()}")
