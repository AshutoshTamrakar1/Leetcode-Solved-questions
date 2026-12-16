-- Problem: 182. Duplicate Emails
-- Link: https://leetcode.com/problems/duplicate-emails/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/duplicate-emails/submissions/892223592/

# Write your MySQL query statement below
select email from Person group by email Having Count(email) > 1 ;
