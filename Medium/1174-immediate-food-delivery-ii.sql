-- Problem: 1174. Immediate Food Delivery II
-- Link: https://leetcode.com/problems/immediate-food-delivery-ii/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/immediate-food-delivery-ii/submissions/1528812774/

# Write your MySQL query statement below
SELECT  ROUND( (SUM(order_date = customer_pref_delivery_date) / COUNT(*)) * 100, 2) AS immediate_percentage
FROM delivery
WHERE (customer_id, order_date) in (SELECT customer_id, min(order_date)
FROM delivery GROUP BY customer_id);
