-- Problem: 1731. The Number of Employees Which Report to Each Employee
-- Link: https://leetcode.com/problems/the-number-of-employees-which-report-to-each-employee/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/the-number-of-employees-which-report-to-each-employee/submissions/1535694381/

# Write your MySQL query statement below
SELECT e.employee_id,e.name,count(e2.reports_to) as reports_count,ROUND(AVG(e2.age*1.0),0) as average_age
FROM employees e INNER JOIN employees e2 ON e.employee_id=e2.reports_to
WHERE e2.reports_to IS NOT NULL
GROUP BY e.employee_id,e.name
ORDER BY e.employee_id;
