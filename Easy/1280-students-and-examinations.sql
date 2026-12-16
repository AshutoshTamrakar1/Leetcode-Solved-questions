-- Problem: 1280. Students and Examinations
-- Link: https://leetcode.com/problems/students-and-examinations/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/students-and-examinations/submissions/1522871418/

# Write your MySQL query statement below
SELECT s.student_id,s.student_name, sub.subject_name, count(e.student_id) as attended_exams
FROM students s CROSS JOIN subjects sub
LEFT JOIN examinations e
ON s.student_id = e.student_id AND e.subject_name = sub.subject_name
GROUP BY s.student_id, sub.subject_name
ORDER BY s.student_id, sub.subject_name;
