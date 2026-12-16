-- Problem: 2356. Number of Unique Subjects Taught by Each Teacher
-- Link: https://leetcode.com/problems/number-of-unique-subjects-taught-by-each-teacher/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/number-of-unique-subjects-taught-by-each-teacher/submissions/1531068412/

# Write your MySQL query statement below
SELECT teacher_id, COUNT(DISTINCT subject_id) AS cnt
FROM teacher
GROUP BY teacher_id;
