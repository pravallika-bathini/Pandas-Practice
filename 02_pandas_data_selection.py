import pandas as pd

# Create DataFrame
data = {
    "Name": ["Asha", "Ravi", "Priya", "Kiran"],
    "Age": [22, 24, 23, 25],
    "Salary": [25000, 35000, 30000, 40000],
    "Department": ["HR", "IT", "IT", "HR"]
}

df = pd.DataFrame(data)

# 1. Select one column
print(df["Name"])

# 2. Select multiple columns
print(df[["Name", "Salary"]])

# 3. Select rows using loc
print(df.loc[0])

# 4. Select rows using iloc
print(df.iloc[1:3])

# 5. Select specific rows and columns
print(df.loc[0:2, ["Name", "Salary"]])

# 6. Select first two rows
print(df.head(2))
