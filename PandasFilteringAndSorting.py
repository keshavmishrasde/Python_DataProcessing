import pandas as pd

n = int(input("Enter number of students: "))
records = []

for i in range(n):
    name, marks, attendance = input("Enter name, marks and attendance: ").split()

    records.append({
        "name": name,
        "marks": int(marks),
        "attendance": int(attendance)
    })

df = pd.DataFrame(records)

eligible = df[
    (df["marks"] >= 60) &
    (df["attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["marks", "name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    for _, row in eligible.iterrows():
        print(row["name"], row["marks"], row["attendance"])

    print("Total Eligible:", len(eligible))