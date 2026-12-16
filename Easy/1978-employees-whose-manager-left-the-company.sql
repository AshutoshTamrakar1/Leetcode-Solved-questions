-- Problem: 1978. Employees Whose Manager Left the Company
-- Link: https://leetcode.com/problems/employees-whose-manager-left-the-company/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/employees-whose-manager-left-the-company/submissions/1539022052/

# Write your MySQL query statement below
SELECT employee_id
FROM employees
WHERE salary < 30000 AND manager_id NOT IN (SELECT employee_id FROM employees)
ORDER BY employee_id;
