-- =========================================
-- DA-13 : Sales Performance Analyzer
-- SQL Analysis
-- =========================================

-- 1. Total Revenue

SELECT
    SUM(Sales) AS Total_Revenue
FROM sales;

-- 2. Total Orders

SELECT
    COUNT(Order_ID) AS Total_Orders
FROM sales;

-- 3. Sales By Product

SELECT
    Product,
    SUM(Sales) AS Revenue
FROM sales
GROUP BY Product;

-- 4. Sales By City

SELECT
    City,
    SUM(Sales) AS Revenue
FROM sales
GROUP BY City;

-- 5. Monthly Sales

SELECT
    strftime('%m', Order_Date) AS Month,
    SUM(Sales) AS Revenue
FROM sales
GROUP BY Month;

-- 6. Top Product

SELECT
    Product,
    SUM(Sales) AS Revenue
FROM Sales
GROUP BY Product
ORDER BY Revenue DESC
LIMIT 1;

-- 7. Lowest Product

SELECT
    Product,
    SUM(Sales) AS Revenue
FROM sales
GROUP BY Product
ORDER BY Revenue ASC
LIMIT 1;

-- 8. Top City

SELECT
    City,
    SUM(Sales) AS Revenue
FROM sales
GROUP BY City
ORDER BY Revenue DESC
LIMIT 1;

-- 9. Lowest City

SELECT
    City,
    SUM(Sales) AS Revenue
FROM sales
GROUP BY City
ORDER BY Revenue ASC
LIMIT 1;

-- 10. Average Order Value

SELECT
    AVG(Sales) AS Average_Order_Value
FROM sales:
