-- Problem: 1164. Product Price at a Given Date
-- Link: https://leetcode.com/problems/product-price-at-a-given-date/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/product-price-at-a-given-date/submissions/1538045127/

# Write your MySQL query statement below
WITH rnk AS (
    SELECT product_id, new_price AS price,
           RANK() OVER (PARTITION BY product_id ORDER BY change_date DESC) AS rnk
    FROM products
    WHERE change_date <= '2019-08-16'
)

SELECT p.product_id, COALESCE(r.price, 10) AS price
FROM (SELECT DISTINCT product_id FROM products) p
LEFT JOIN rnk r ON p.product_id = r.product_id AND r.rnk = 1;
