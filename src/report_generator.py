# report_generator.py

import pandas as pd

df = pd.read_csv("../data/sample_customer_data.csv")

report = {
    "Total Records": len(df),
    "Missing Values": df.isnull().sum().to_dict(),
    "Duplicates": int(df.duplicated().sum())
}

with open("../reports/report.txt", "w") as file:
    for key, value in report.items():
        file.write(f"{key}: {value}\n")

print("Report Generated")