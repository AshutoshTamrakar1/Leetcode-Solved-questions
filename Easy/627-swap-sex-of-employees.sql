-- Problem: 627. Swap Sex of Employees
-- Link: https://leetcode.com/problems/swap-sex-of-employees/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/swap-salary/submissions/886887644/

# Write your MySQL query statement below
update Salary
set sex = case 
when sex = 'm' then 'f'
when sex = 'f' then 'm'
end;
