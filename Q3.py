import pandas as pd

n = int(input())

data = []

for i in range(n):
    category, value = input().split()
    data.append([category, value])

df = pd.DataFrame(data, columns=["category", "value"])

df["value"] = pd.to_numeric(df["value"], errors="coerce")

missing_count = df["value"].isna().sum()

df["value"] = df.groupby("category")["value"].transform(
    lambda x: x.fillna(x.mean())
)

print("Missing Values Filled:", missing_count)

print("Category Averages:")

averages = df.groupby("category")["value"].mean().sort_index()

for category, avg in averages.items():
    print(f"{category}: {avg:.2f}")

df.to_csv("cleaned_data.csv", index=False)