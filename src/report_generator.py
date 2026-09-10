# report_generator.py
# Import necessary libraries
import pandas as pd

# Read the CSV file into a DataFrame
df = pd.read_csv("../data/sample_customer_data.csv")

# Generate a report with total records, missing values, and duplicates
report = {
    "Total Records": len(df),
    "Missing Values": df.isnull().sum().to_dict(),
    "Duplicates": int(df.duplicated().sum())
}

# Write the report to a text file
with open("../reports/report.txt", "w") as file:
    for key, value in report.items():
        file.write(f"{key}: {value}\n")

print("Report Generated")