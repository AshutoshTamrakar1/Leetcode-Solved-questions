-- Problem: 1045. Customers Who Bought All Products
-- Link: https://leetcode.com/problems/customers-who-bought-all-products/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/customers-who-bought-all-products/submissions/1534633886/

# Write your MySQL query statement below
SELECT c.customer_id
FROM customer c
JOIN product p ON c.product_key = p.product_key
GROUP BY c.customer_id
HAVING COUNT(DISTINCT c.product_key) = (SELECT COUNT(product_key) FROM product);
