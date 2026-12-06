import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

data = []

for i in range(n):
    label, sales = input().split()
    data.append([label, float(sales)])

df = pd.DataFrame(data, columns=["label", "sales"])

# Total sales
total = df["sales"].sum()

# Highest sales
idx = df["sales"].idxmax()
highest_label = df.loc[idx, "label"]
highest_sales = df.loc[idx, "sales"]

print(f"Total Sales: {total:.2f}")
print(f"Highest Sales: {highest_label} {highest_sales:.2f}")

# Line Chart
plt.figure()
plt.plot(df["label"], df["sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.savefig("sales_line.png")
plt.close()

# Seaborn Bar Chart
plt.figure()
sns.barplot(x=range(n), y=df["sales"])
plt.xticks(range(n), df["label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.savefig("sales_bar.png")
plt.close()