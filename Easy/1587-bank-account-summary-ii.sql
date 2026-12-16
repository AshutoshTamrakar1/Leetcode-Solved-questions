-- Problem: 1587. Bank Account Summary II
-- Link: https://leetcode.com/problems/bank-account-summary-ii/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/bank-account-summary-ii/submissions/892230614/

# Write your MySQL query statement below
select name, sum(amount) as balance from Users left join Transactions on Users.account = Transactions.account group by Transactions.account having sum(amount)>10000;
