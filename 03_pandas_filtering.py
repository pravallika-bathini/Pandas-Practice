import pandas as pd

data = {
    "Name": ["Asha", "Ravi", "Priya", "Kiran", "John"],
    "Age": [22, 24, 23, 25, 26],
    "Salary": [25000, 35000, 30000, 40000, 45000],
    "Department": ["HR", "IT", "IT", "HR", "Finance"]
}

df = pd.DataFrame(data)

# Salary greater than 30000
print(df[df["Salary"] > 30000])

# Employees from IT department
print(df[df["Department"] == "IT"])

# Salary between 25000 and 40000
print(df[(df["Salary"] >= 25000) & (df["Salary"] <= 40000)])

# Multiple conditions
print(df[(df["Age"] > 23) & (df["Salary"] > 30000)])

# Using isin()
print(df[df["Department"].isin(["HR", "IT"])])

# Using query()
print(df.query("Salary > 30000"))
