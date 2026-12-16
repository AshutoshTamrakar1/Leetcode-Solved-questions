-- Problem: 1158. Market Analysis I
-- Link: https://leetcode.com/problems/market-analysis-i/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/market-analysis-i/submissions/891375411/

# Write your MySQL query statement below
select user_id as buyer_id,join_date, count(o.buyer_id) as orders_in_2019 from Users u left join Orders o 
on u.user_id = o.buyer_id and year(o.order_date) = 2019 group by u.user_id
