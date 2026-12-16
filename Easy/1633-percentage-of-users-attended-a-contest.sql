-- Problem: 1633. Percentage of Users Attended a Contest
-- Link: https://leetcode.com/problems/percentage-of-users-attended-a-contest/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/percentage-of-users-attended-a-contest/submissions/1525158726/

# Write your MySQL query statement below
    SELECT r.contest_id,
    ROUND((COUNT(u.user_id)/(SELECT COUNT(DISTINCT user_id ) FROM users))*100,2) AS percentage
    FROM users u JOIN register r
    ON u.user_id = r.user_id
    GROUP BY r.contest_id
    ORDER BY percentage DESC, r.contest_id ASC;
