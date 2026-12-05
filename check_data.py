
import pandas as pd

# Load the electricity dataset
df = pd.read_csv("Steel_industry_data.csv")

# Display basic information
print("\nDATASET LOADED SUCCESSFULLY!")
print("\nNumber of rows and columns:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values in each column:")
print(df.isnull().sum())
