-- analysis_queries.sql

-- fetch all the records from the customers table
SELECT COUNT(*) FROM customers;

-- fetch the average, maximum, and minimum salary from the customers table
SELECT AVG(Salary)
FROM customers;

SELECT MAX(Salary)
FROM customers;

SELECT MIN(Salary)
FROM customers;

-- fetch the count of customers grouped by their age
SELECT Age,
       COUNT(*)
FROM customers
GROUP BY Age;