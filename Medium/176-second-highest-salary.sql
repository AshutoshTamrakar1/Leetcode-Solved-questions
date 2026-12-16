-- Problem: 176. Second Highest Salary
-- Link: https://leetcode.com/problems/second-highest-salary/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/second-highest-salary/submissions/888163581/

# Write your MySQL query statement below
select max(salary) as SecondHighestSalary from Employee where salary not in(select max(salary) from Employee);
