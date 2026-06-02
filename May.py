import pandas as pd

# creating a dataframe from a dictionary
data = {
    "name": ["ALice", "Bob", "Oscar", "Enzo", "Charlie"],
    "age": [20, 21, 22, 23, 24],
    "Student ID": [1001, 1002, 1003, 1004, 1005],
    "Course": [
        "Computer Science",
        "Data Science ",
        "Physics",
        "Chemistry",
        "Information technology",
    ],
}
df = pd.DataFrame(data)
print(df)
# Statistics summary of the dataframe
print(df.describe())
# Accessing the first 5 rows of the dataframe
print(df.head())
# Accessing the last 5 rows of the dataframe
print(df.tail())
# Accesing a specific row ot the dataframe using iloc method
print(df.iloc[0])  # accessing the first row of the dataframe
print(df.iloc[0:2])  # first two rows
print(df)
# filtering data
print(
    df[df["age"] > 21]
)  # filtering the dataframe to show only rows where age is greater than 21
print(
    df[df["Course"].str.contains("Data")]
)  # filtering the dataframe to show only rows where the Course column contains the word "Data"
print(
    df[df["Course"].str.contains("Physics")]
)  # filtering the dataframe to show only rows where the Course column contains the word "Physics"uu
