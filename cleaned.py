import pandas as pd

# Load data
df = pd.read_csv(r"C:\Users\leisi\OneDrive\Documents\7 Sales_Data_Dirty.csv")

# Explore data
print(df.head())
print(df.tail())
print(df.describe())
print(df.shape)
print(df.columns)

# Check missing values
print(df.isnull().sum())

# Check unique values
print(df["Region"].unique())

# Standardize text
df["Region"] = df["Region"].str.lower()

# Fix inconsistencies
df["Region"] = df["Region"].replace({"soth": "south", "est": "east", "wst": "west"})

# Verify cleaning
print(df["Region"].unique())
# Remove spaces
df.columns = df.columns.str.strip()
print("Data cleaned and saved successfully.")
# fill missing values with median
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
# fill missing values with mode
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Product"] = df["Product"].fillna(df["Product"].mode()[0])
df["Customer ID"] = df["Customer ID"].fillna(df["Customer ID"].mode()[0])
print(df.columns)
# Remove commas
df["Price"] = df["Price"].str.replace(",", "", regex=False)
# Convert to numeric
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
# Fill missing values with mean
df["Price"] = df["Price"].fillna(df["Price"].mean(), inplace=True)
# Save cleaned data
df.to_csv(r"C:\Users\leisi\OneDrive\Documents\Sales_Data_Cleaned.csv", index=False)
