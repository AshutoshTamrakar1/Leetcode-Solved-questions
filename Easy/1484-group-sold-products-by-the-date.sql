-- Problem: 1484. Group Sold Products By The Date
-- Link: https://leetcode.com/problems/group-sold-products-by-the-date/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/group-sold-products-by-the-date/submissions/887573042/

# Write your MySQL query statement below
SELECT sell_date, COUNT(distinct product) AS num_sold,
GROUP_CONCAT(distinct product ORDER BY product) AS products
FROM Activities
GROUP BY sell_date;
