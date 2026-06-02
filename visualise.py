import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\leisi\OneDrive\Documents\Cleaned_Sales_Assignment.csv")
print(df.head())
print(df.head())
# df["Product"].value_counts().plot(kind="bar")
# plt.title("Number of sales per Products")
# plt.xlabel("Products")
# plt.ylabel("frequency")
# plt.show()

# identify top_performing region based on total sales
#  and visualise the results using a bar chart
# group sales by region
regional_sales = df.groupby("Region")["Sales"].sum()
# Display results
print(regional_sales)
# create bar chart
regional_sales.plot(kind="bar")
# Add tittle and labels
plt.title("Total sales by region")
plt.xlabel("Region")/
plt.ylabel("Total sales")
# Display
plt.show()
