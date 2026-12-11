import pandas as pd

# 1. Create a Series
data = [10, 20, 30, 40, 50]
series = pd.Series(data)

print("Series:")
print(series)

# 2. Create a DataFrame
students = {
    "Name": ["Asha", "Ravi", "Priya", "Kiran"],
    "Age": [22, 24, 23, 25],
    "Marks": [85, 90, 78, 88]
}

df = pd.DataFrame(students)

print("\nDataFrame:")
print(df)

# 3. Display first rows
print(df.head())

# 4. Display information
print(df.info())

# 5. Statistical summary
print(df.describe())

# 6. Select a column
print(df["Name"])
