-- Problem: 596. Classes With at Least 5 Students
-- Link: https://leetcode.com/problems/classes-with-at-least-5-students/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/classes-with-at-least-5-students/submissions/1533543140/

# Write your MySQL query statement below
SELECT class
FROM courses
GROUP BY class
HAVING COUNT(DISTINCT student) >= 5;
