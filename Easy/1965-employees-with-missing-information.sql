-- Problem: 1965. Employees With Missing Information
-- Link: https://leetcode.com/problems/employees-with-missing-information/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/employees-with-missing-information/submissions/888148741/

# Write your MySQL query statement below
select employee_id from Employees where employee_id not in (select employee_id from Salaries)
union
select employee_id from Salaries where employee_id not in (select employee_id from Employees)
order by employee_id;
