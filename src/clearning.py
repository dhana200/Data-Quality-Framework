# cleaning.py

import pandas as pd

df = pd.read_csv("../data/sample_customer_data.csv")

df = df.drop_duplicates()

df["Name"] = df["Name"].fillna("Unknown")

df["Email"] = df["Email"].fillna("Not Available")

df["Age"] = pd.to_numeric(
    df["Age"],
    errors="coerce"
)

clean_df = df.dropna(subset=["Age"])

clean_df.to_csv(
    "../data/cleaned_customer_data.csv",
    index=False
)

print("Data cleaned successfully")