-- Problem: 619. Biggest Single Number
-- Link: https://leetcode.com/problems/biggest-single-number/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/biggest-single-number/submissions/1534575503/

# Write your MySQL query statement below
SELECT MAX(num) AS num
FROM (
    SELECT num
    FROM mynumbers
    GROUP BY num
    HAVING COUNT(*) = 1
) a;
