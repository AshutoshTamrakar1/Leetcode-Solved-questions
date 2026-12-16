-- Problem: 1581. Customer Who Visited but Did Not Make Any Transactions
-- Link: https://leetcode.com/problems/customer-who-visited-but-did-not-make-any-transactions/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/customer-who-visited-but-did-not-make-any-transactions/submissions/888801053/

# Write your MySQL query statement below
select v.customer_id,count(v.visit_id) as count_no_trans from Visits v
where visit_id not in (select visit_id from Transactions) group by v.customer_id;
