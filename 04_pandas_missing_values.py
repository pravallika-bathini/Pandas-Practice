import pandas as pd
import numpy as np

data = {
    "Name": ["Asha", "Ravi", "Priya", "Kiran"],
    "Age": [22, np.nan, 23, 25],
    "Salary": [25000, 35000, np.nan, 40000],
    "Department": ["HR", "IT", None, "HR"]
}

df = pd.DataFrame(data)

# Check missing values
print(df.isnull())

# Count missing values
print(df.isnull().sum())

# Total missing values
print(df.isnull().sum().sum())

# Drop missing rows
print(df.dropna())

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())

df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

df["Department"] = df["Department"].fillna("Unknown")

print(df)

# Check duplicates
print(df.duplicated())

# Remove duplicates
df = df.drop_duplicates()

print(df)
