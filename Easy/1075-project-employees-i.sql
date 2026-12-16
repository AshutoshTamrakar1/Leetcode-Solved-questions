-- Problem: 1075. Project Employees I
-- Link: https://leetcode.com/problems/project-employees-i/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/project-employees-i/submissions/1525140620/

# Write your MySQL query statement below
WITH i AS (
SELECT p.project_id, p.employee_id, e.experience_years
FROM project p JOIN employee e
ON p.employee_id = e.employee_id)

SELECT project_id, ROUND(AVG(experience_years),2) AS average_years
FROM i
GROUP BY project_id;
