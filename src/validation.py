# validation.py

# Import necessary libraries
import pandas as pd
import os
# Define the path to the Excel file
Excel_File_Path = os.path.join('..', 'data', 'sample_customer_data.csv')

# Read the CSV file into a DataFrame
df = pd.read_csv(Excel_File_Path)

# Total number of records in the DataFrame
print("Total Records:", len(df))

# Missing values in each column
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate rows in the DataFrame
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Invalid Age Values
print("\nInvalid Age Values:")
invalid_age = pd.to_numeric(
    df["Age"],
    errors="coerce"
).isnull()
print(df[invalid_age])