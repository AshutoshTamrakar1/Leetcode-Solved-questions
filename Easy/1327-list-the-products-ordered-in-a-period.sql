-- Problem: 1327. List the Products Ordered in a Period
-- Link: https://leetcode.com/problems/list-the-products-ordered-in-a-period/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/list-the-products-ordered-in-a-period/submissions/1553671237/

# Write your MySQL query statement below
SELECT p.product_name, SUM(o.unit) AS unit
FROM products p JOIN orders o
ON p.product_id = o.product_id
WHERE o.order_date BETWEEN '2020-02-01' AND '2020-02-29'
GROUP BY p.product_name
HAVING unit >= 100;
