-- Problem: 1873. Calculate Special Bonus
-- Link: https://leetcode.com/problems/calculate-special-bonus/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/calculate-special-bonus/submissions/886882859/

select employee_id,
if(employee_id%2=1 and name not LIKE 'M%' , salary,0) as bonus
from Employees order by employee_id;
