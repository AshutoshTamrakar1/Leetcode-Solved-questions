-- Problem: 584. Find Customer Referee
-- Link: https://leetcode.com/problems/find-customer-referee/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/find-customer-referee/submissions/886428226/

# Write your MySQL query statement below
select name from Customer where referee_id != 2 or referee_id is null;
