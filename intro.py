import pandas as pd

df = pd.read_csv(r"C:\Users\leisi\OneDrive\Documents\Cleaned_Sales_Assignment.csv")
print(df)
# creating a new dataframe with only the columns we need
mydatasets = {"cars": ["BMW", "Audi", "Mercedes"], "sales": [100, 150, 200]}
myvar = pd.DataFrame(mydatasets)
print(myvar)
# pandas series
a = [1, 2, 3, 4, 5]
myvar = pd.Series(a)
print(myvar)
# accessing the first element of the series
print(myvar[0])
# labels
a = [1, 2, 3, 4, 5]
myvar = pd.Series(a, index=["a", "b", "c", "d", "e"])
print(myvar)
print(myvar["a"])  # accessing the first element of the series using the label
# creating a series from a dictionary
calories = {"day1": 420, "day2": 380, "day3": 390}
myvar = pd.Series(calories)
print(myvar)
print(myvar["day1"])  # accessing the first element of the series using the label
# creating a series from a dictionary with custom labels
calories = {"day1": 420, "day2": 380, "day3": 390}
myvar = pd.Series(calories, index=["day1", "day2", "day3"])
print(myvar)
print(myvar["day1"])  # accessing the first element of the series using the label
# creating a series from a dictionary with custom labels and missing values
calories = {"day1": 420, "day2": 380, "day3": 390}
myvar = pd.Series(calories, index=["day1", "day2", "day3", "day4"])
print(myvar)
print(myvar["day4"])  # accessing the missing value, which will return NaN
# creating a series from a dictionary with custom labels and missing values, and filling the missing values with a default value
# calories = {"day1": 420, "day2": 380, "day3": 390}
# myvar = pd.Series(calories, index=["day1", "day2", "day3", "day4"], fill_value=0)
# print(myvar)
# print(myvar["day4"])  # accessing the missing value, which will return 0
# reating a dataframe from two series
data = {
    "calories": [420, 380, 390],
    "duration": [50, 40, 45],
    "day": ["day1", "day2", "day3"],
    "names": ["John", "Jane", "Doe"],
}
df = pd.DataFrame(data)
print(df)
# locare a specific row in the dataframe using the loc method
print(df.loc[0])  # accessing the first row of the dataframe
# Creating my own dataset then indexing it
students = {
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
    "Year of Study": [2, 3, 4, 1, 2],
    "semester": ["Fall", "Spring", "Fall", "Spring", "Fall"],
    "School": ["Engineering", "Science", "Arts", "Business", "Law"],
    "GPA": [3.5, 3.8, 3.2, 3.9, 3.6],
    "Graduation Year": [2023, 2024, 2025, 2026, 2027],
    "Internship": ["Google", "Microsoft", "Amazon", "Facebook", "Apple"],
}  # creating a dataframe from the students dataset
myvar = pd.DataFrame(students, index=["a", "b", "c", "d", "e"])
print(myvar)
# accessing the first row of the dataframe using the loc method
print(myvar.loc["e"])
