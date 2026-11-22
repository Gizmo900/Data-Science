
#This program reads marketing campaign data from an Excel file.
#It displays some rows, summarises the data and calculates the mean, 
# median and mode of revenue. It then removes rows with missing clicks or
# campaign IDs and replaces zero revenue values with the mean 
# calculated before those rows were removed. 
# The changes affect only the data in memory, so the original Excel file stays the same.


# Load the Excel file into a table called snack_stall
import pandas as pd
snack_stall = pd.read_excel(r"C:\Users\parsa\OneDrive\Desktop\Jetlearn coding\DataScience\school_snack_stall.xlsx")

# Show the first 5 rows and the last 20 rows
print(snack_stall.head())
print(snack_stall.tail(20))

# Show the column names and how many entries are filled in
print(snack_stall.info())


# Show a summary of the numbers in each numeric column
print(snack_stall.describe())

mean_revenue = snack_stall['revenue'].mean()
# Calculating the mean of the 'revenue' column

# Calculate the mean (average), median (middle) and mode (most common) revenue
print(f"Mean revenue: £{mean_revenue:.2f}")
print(f"Median revenue: £{snack_stall['revenue'].median():.2f}")
print(f"Mode revenue: £{snack_stall['revenue'].mode()[0]:.2f}")

snack_stall = snack_stall.dropna(subset = ['snack'])
print(snack_stall.head())

# Remove rows where the advert code is missing
snack_stall = snack_stall.dropna(subset = ['revenue'])
print(snack_stall.head(30))


# Show the first 30 cleaned rows and count how many rows remain
snack_stall["revenue"] = snack_stall["revenue"].replace(0, mean_revenue)
print(snack_stall.head(30))