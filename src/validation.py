# validation.py

import pandas as pd

df = pd.read_csv("../data/sample_customer_data.csv")

print("Total Records:", len(df))

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nInvalid Age Values:")

invalid_age = pd.to_numeric(
    df["Age"],
    errors="coerce"
).isnull()

print(df[invalid_age])