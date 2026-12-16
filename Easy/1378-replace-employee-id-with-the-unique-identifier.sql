-- Problem: 1378. Replace Employee ID With The Unique Identifier
-- Link: https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/replace-employee-id-with-the-unique-identifier/submissions/1488719622/

# Write your MySQL query statement below
select u.unique_id, e.name
from employees e left join employeeuni u
on e.id = u.id;
