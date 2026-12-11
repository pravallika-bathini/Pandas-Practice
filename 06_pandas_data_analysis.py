import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile"],
    "Category": ["Electronics", "Electronics", "Electronics",
                 "Electronics", "Electronics"],
    "Sales": [50000, 30000, 20000, 60000, 35000],
    "Profit": [10000, 5000, 4000, 12000, 6000]
}

df = pd.DataFrame(data)

# Total sales
print("Total Sales:", df["Sales"].sum())

# Average sales
print("Average Sales:", df["Sales"].mean())

# Maximum sales
print("Maximum Sales:", df["Sales"].max())

# Minimum sales
print("Minimum Sales:", df["Sales"].min())

# Total profit
print("Total Profit:", df["Profit"].sum())

# Product-wise sales
print(df.groupby("Product")["Sales"].sum())

# Product-wise profit
print(df.groupby("Product")["Profit"].sum())

# Highest sales record
print(df.loc[df["Sales"].idxmax()])

# Add new column
df["Profit_Percentage"] = (df["Profit"] / df["Sales"]) * 100

print(df)
