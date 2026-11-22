
#This program reads marketing campaign data from an Excel file.
#It displays some rows, summarises the data and calculates the mean, 
# median and mode of revenue. It then removes rows with missing clicks or
# campaign IDs and replaces zero revenue values with the mean 
# calculated before those rows were removed. 
# The changes affect only the data in memory, so the original Excel file stays the same.

import pandas as pd
df = pd.read_excel(r"C:\Users\parsa\OneDrive\Desktop\Jetlearn coding\DataScience\marketing-campaigns-v1.0.0-analysis (2).xlsx")
print(df.head())
print(df.tail(20))
print(df.info())
print(df.describe())
mean_revenue = df['revenue'].mean()
print("Mean revenue:", mean_revenue)
print("Median revenue:", df['revenue'].median())
print("Mode revenue:", df['revenue'].mode())
df = df.dropna(subset = ['clicks'])
print(df.head())
df = df.dropna(subset = ['campaign_id'])
print(df.head(30))
df["revenue"] = df["revenue"].replace(0, mean_revenue)
print(df.head(30))