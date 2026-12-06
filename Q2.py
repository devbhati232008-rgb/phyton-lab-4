import pandas as pd

n = int(input())

data = []

for i in range(n):
    name, marks, attendance = input().split()
    data.append([name, int(marks), int(attendance)])

df = pd.DataFrame(data, columns=["name", "marks", "attendance"])

eligible = df[
    (df["marks"] >= 60) &
    (df["attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["marks", "name"],
    ascending=[False, True]
)

if len(eligible) == 0:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))

print("Total Eligible Count:", len(eligible))