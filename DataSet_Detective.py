import pandas as pd

# Load dataset (example: CSV file)
df = pd.read_csv("synthetic_dataset.csv")

# Display top rows
print("\n--- Top 5 Rows ---")
print(df.head())

# Find column with highest average value (numeric columns only)
numeric_cols = df.select_dtypes(include='number')
highest_column = numeric_cols.mean().idxmax()

print("\nColumn with Highest Average Value:", highest_column)

# Count missing values
print("\n--- Missing Values Count ---")
print(df.isnull().sum())

#  Basic summary statistics
print("\n--- Summary Statistics ---")
print(df.describe())

