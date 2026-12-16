-- Problem: 185. Department Top Three Salaries
-- Link: https://leetcode.com/problems/department-top-three-salaries/
-- Difficulty: Hard
-- Language: MySQL
-- Submission: https://leetcode.com/problems/department-top-three-salaries/submissions/1539038875/

# Write your MySQL query statement below
WITH rnk AS (
    SELECT d.name AS Department, 
           e.departmentId, 
           e.name AS Employee, 
           e.salary AS Salary, 
           DENSE_RANK() OVER (PARTITION BY e.departmentId ORDER BY e.salary DESC) AS rnk
    FROM employee e 
    JOIN department d ON e.departmentId = d.id
)
SELECT Department, Employee, Salary
FROM rnk 
WHERE rnk <= 3;
