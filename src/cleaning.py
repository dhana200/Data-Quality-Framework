# cleaning.py

# Import necessary libraries
import pandas as pd

# Read the CSV file into a DataFrame
df = pd.read_csv("../data/sample_customer_data.csv")

# Drop duplicate rows
df = df.drop_duplicates()

# Input missing values in the 'Name' column with 'Unknown'
df["Name"] = df["Name"].fillna("Unknown")

# Input missing values in the 'Email' column with 'Not Available'
df["Email"] = df["Email"].fillna("Not Available")

# Convert the 'Age' column to numeric values and turn invalid values into NaN
df["Age"] = pd.to_numeric(
    df["Age"],
    errors="coerce"
)
# Input missing values in the 'Age' column with the mean age
mean_age = df["Age"].mean()
df["Age"] = df["Age"].fillna(mean_age)

# Save the cleaned DataFrame to a new CSV file
clean_df = df.copy()
clean_df.to_csv(
    "../data/cleaned_customer_data.csv",
    index=False
)

print("Data cleaned successfully")