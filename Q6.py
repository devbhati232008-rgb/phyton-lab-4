import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())

data = []

for i in range(n):
    product, category, quantity, price = input().split()
    data.append([product, category, int(quantity), float(price)])

df = pd.DataFrame(data, columns=[
    "product", "category", "quantity", "price"
])

# Calculate revenue
df["revenue"] = df["quantity"] * df["price"]

# Total revenue
total = df["revenue"].sum()
print(f"Total Revenue: {total:.2f}")

# Product-wise revenue
product_revenue = df.groupby("product")["revenue"].sum().reset_index()

product_revenue = product_revenue.sort_values(
    by=["revenue", "product"],
    ascending=[False, True]
)

top = product_revenue.iloc[0]

print(f"Highest Revenue Product: {top['product']} {top['revenue']:.2f}")

# Category-wise revenue
category_summary = df.groupby("category")["revenue"].sum().reset_index()

category_summary = category_summary.sort_values("category")

print("Category Revenue:")

for _, row in category_summary.iterrows():
    print(f"{row['category']}: {row['revenue']:.2f}")

# Save CSV file
category_summary.to_csv("category_report.csv", index=False)

# Seaborn Bar Chart
plt.figure()
sns.barplot(data=category_summary, x="category", y="revenue")

plt.title("Category Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")

plt.savefig("category_sales.png")
plt.close()