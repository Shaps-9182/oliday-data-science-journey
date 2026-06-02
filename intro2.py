import pandas as pd

# loading a dataset from a csv file
df = pd.read_csv(r"C:\Users\leisi\OneDrive\Documents\7 Sales_Data_Dirty.csv")
print(df)
# Analsing the dataset
# printing the first 5 rows of the dataset
print(df.head(5))
# printing the last 5 rows of the dataset
print(df.tail(5))
# printing the number of rows and columns in the dataset
print(df.shape)
# printing the column names of the dataset
print(df.columns)
# printing the data types of the columns in the dataset
print(df.dtypes)
# information about the dataset
print(df.info())
# statistical summary of the dataset
# cleaning the dataset
# deleting a row from the dataset with missing values
df.dropna(inplace=True)
print(df)
# Drop columns with missing values
df.dropna(axis=1, inplace=True)
print(df)
# Drop specific columns
df.dropna(subset=["Region"], inplace=True)
print(df)
# Fill with a constant value
df.fillna(0, inplace=True)
print(df)
# Fill a specific column
df[" Price "] = df[" Price "].fillna(2000)
print(df)
# Fill with the mean value of the column
# Step 1: Clean text (if needed)
df["Price"] = df["Price"].str.replace("Ksh", "").str.strip()

# Step 2: Convert to numeric
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Step 3: Fill missing values
df["Price"] = df["Price"].fillna(df["Price"].mean())
