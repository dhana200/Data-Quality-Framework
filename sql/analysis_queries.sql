-- analysis_queries.sql

SELECT COUNT(*) FROM customers;

SELECT AVG(Salary)
FROM customers;

SELECT MAX(Salary)
FROM customers;

SELECT MIN(Salary)
FROM customers;

SELECT Age,
       COUNT(*)
FROM customers
GROUP BY Age;