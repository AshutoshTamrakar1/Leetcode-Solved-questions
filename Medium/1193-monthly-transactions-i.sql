-- Problem: 1193. Monthly Transactions I
-- Link: https://leetcode.com/problems/monthly-transactions-i/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/monthly-transactions-i/submissions/1527324508/

# Write your MySQL query statement below
SELECT DATE_FORMAT(trans_date, '%Y-%m') AS month, 
country, COUNT(*) AS trans_count,
SUM(state = 'approved') AS approved_count,
SUM(amount) as trans_total_amount,
SUM(IF(state = 'approved', amount, 0)) AS approved_total_amount
FROM transactions
GROUP BY month, country;
