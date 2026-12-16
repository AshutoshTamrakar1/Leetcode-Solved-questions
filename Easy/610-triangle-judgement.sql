-- Problem: 610. Triangle Judgement
-- Link: https://leetcode.com/problems/triangle-judgement/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/triangle-judgement/submissions/1536834339/

# Write your MySQL query statement below
SELECT x,y,z, CASE WHEN ABS(x) + ABS(y) > ABS(z) AND ABS(x) + ABS(z) > ABS(y) AND ABS(y) + ABS(z) > ABS(x) THEN 'Yes'
ELSE 'No' END AS triangle
FROM triangle;
