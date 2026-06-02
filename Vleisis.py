import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv(r"C:\Users\leisi\OneDrive\Documents\Cleaned_Sales_Assignment.csv")
# View dataset
print(df.head())
df.columns = [df.columns.str.strip()]
print(df.columns)
# line chart for sales over time
# plt.plot(df["Price"], df["Sales"])
# plt.title("Monthly Sales")
# plt.xlabel("Price")
# plt.ylabel("Sales")
# plt.show()
# hist chart for sales by category
# plt.hist(df["Sales"], bins=10, color="green", edgecolor="black")
# plt.title("Sales Distribution")
# plt.xlabel("Sales")
# plt.ylabel("Frequency")
# plt.figure(figsize=(10, 6))
# plt.show()
# bar chart for sales by category
plt.figure(figsize=(10, 6))

plt.bar(df["Product"].squeeze(), df["Sales"].squeeze(), color="red")

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
