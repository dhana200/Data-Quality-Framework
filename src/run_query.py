# Import the CSV module to read customer data from the CSV file.
import csv
# Import SQLite support to create a database and run SQL queries.
import sqlite3
# Import Path to build file paths that work reliably on different systems.
from pathlib import Path


# Find the project folder from this Python file's location.
project_root = Path(__file__).resolve().parent.parent
# Store the path to the sample customer CSV file.
csv_path = project_root / "data" / "sample_customer_data.csv"
# Store the path where the SQLite database will be created.
database_path = project_root / "data" / "customers.db"
# Store the path to the SQL file containing all analysis queries.
queries_path = project_root / "sql" / "analysis_queries.sql"

# Open the SQLite database connection and close it automatically when finished.
with sqlite3.connect(database_path) as connection:
    # Remove the old customers table so the CSV data can be loaded from scratch.
    connection.execute("DROP TABLE IF EXISTS customers")
    # Create a customers table with columns matching the CSV file.
    connection.execute(
        """
        CREATE TABLE customers (
            CustomerID TEXT,
            Name TEXT,
            Age TEXT,
            Email TEXT,
            Salary REAL
        )
        """
    )

    # Open the sample CSV file for reading.
    with csv_path.open(newline="", encoding="utf-8") as csv_file:
        # Read each CSV row using the header names as dictionary keys.
        rows = csv.DictReader(csv_file)
        # Insert every CSV row into the customers table.
        connection.executemany(
            """
            INSERT INTO customers (CustomerID, Name, Age, Email, Salary)
            VALUES (:CustomerID, :Name, :Age, :Email, :Salary)
            """,
            rows,
        )

    # Read all analysis SQL statements from the SQL file.
    sql_text = queries_path.read_text(encoding="utf-8")
    # Split the SQL file at semicolons and ignore empty sections.
    queries = [query.strip() for query in sql_text.split(";") if query.strip()]

    # Run each query in the same order in which it appears in the SQL file.
    for query_number, query in enumerate(queries, start=1):
        # Execute the current SQL query against the customers table.
        cursor = connection.execute(query)
        # Get the names of the columns returned by the query.
        column_names = [column[0] for column in cursor.description]
        # Print the query number, SQL text, and result column names.
        print(f"\nQuery {query_number}:\n{query}\nResults:")
        print(column_names)
        # Print every row returned by the current query.
        for row in cursor.fetchall():
            print(tuple(row))