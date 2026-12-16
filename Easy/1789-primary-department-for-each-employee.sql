-- Problem: 1789. Primary Department for Each Employee
-- Link: https://leetcode.com/problems/primary-department-for-each-employee/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/primary-department-for-each-employee/submissions/1536828448/

# Write your MySQL query statement below
SELECT employee_id,
       CASE WHEN COUNT(DISTINCT department_id) = 1 THEN MIN(department_id)
            ELSE MAX(CASE WHEN primary_flag = 'Y' THEN department_id ELSE NULL END)
       END AS department_id
FROM employee
GROUP BY employee_id;
