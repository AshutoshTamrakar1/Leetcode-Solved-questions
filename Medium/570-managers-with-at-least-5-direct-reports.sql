-- Problem: 570. Managers with at Least 5 Direct Reports
-- Link: https://leetcode.com/problems/managers-with-at-least-5-direct-reports/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/managers-with-at-least-5-direct-reports/submissions/1522882542/

# Write your MySQL query statement below
SELECT e.name FROM employee e JOIN employee emp
ON e.id = emp.managerid
GROUP BY emp.managerid
HAVING count(emp.managerid) >= 5;
