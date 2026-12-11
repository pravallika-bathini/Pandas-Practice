import pandas as pd

data = {
    "Name": ["Asha", "Ravi", "Priya", "Kiran", "John"],
    "Department": ["HR", "IT", "IT", "HR", "Finance"],
    "Salary": [25000, 35000, 30000, 40000, 45000]
}

df = pd.DataFrame(data)

# Group by department
print(df.groupby("Department")["Salary"].mean())

# Total salary by department
print(df.groupby("Department")["Salary"].sum())

# Maximum salary
print(df.groupby("Department")["Salary"].max())

# Count employees
print(df.groupby("Department")["Name"].count())

# Sort ascending
print(df.sort_values("Salary"))

# Sort descending
print(df.sort_values("Salary", ascending=False))

# Multiple aggregations
print(df.groupby("Department")["Salary"].agg(
    ["sum", "mean", "min", "max", "count"]
))
