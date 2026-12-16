-- Problem: 577. Employee Bonus
-- Link: https://leetcode.com/problems/employee-bonus/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/employee-bonus/submissions/1495509738/

# Write your MySQL query statement below
select e.name, b.bonus
from employee e left join bonus b
on e.empid = b.empid
where b.bonus < 1000 or b.bonus is null;
