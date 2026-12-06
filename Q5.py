import pandas as pd

n = int(input())

data = []

for i in range(n):
    name, m1, m2, m3, attendance = input().split()

    data.append([
        name,
        int(m1),
        int(m2),
        int(m3),
        int(attendance)
    ])

df = pd.DataFrame(data, columns=[
    "name", "mark1", "mark2", "mark3", "attendance"
])

# Calculate average
df["average"] = df[["mark1", "mark2", "mark3"]].mean(axis=1)

# Pass or Fail
df["result"] = (
    (df[["mark1", "mark2", "mark3"]] >= 40).all(axis=1)
    & (df["attendance"] >= 75)
)

df["result"] = df["result"].map({True: "Pass", False: "Fail"})

# Class average
class_avg = df["average"].mean()
print(f"Class Average: {class_avg:.2f}")

# Highest average student
topper_index = df["average"].idxmax()
topper = df.loc[topper_index]

print(f"Topper: {topper['name']} {topper['average']:.2f}")

# Number of students who pass
passed = df[df["result"] == "Pass"]
print("Students Passed:", len(passed))

# Failed students
failed = df[df["result"] == "Fail"]["name"].tolist()

if len(failed) == 0:
    print("Failed Students: None")
else:
    print("Failed Students:", ", ".join(failed))

# Save CSV file
df.to_csv("student_report.csv", index=False)

# Display student averages
print("Student Averages:")
for _, row in df.iterrows():
    print(f"{row['name']}: {row['average']:.2f} - {row['result']}")