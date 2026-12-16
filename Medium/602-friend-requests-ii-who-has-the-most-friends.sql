-- Problem: 602. Friend Requests II: Who Has the Most Friends
-- Link: https://leetcode.com/problems/friend-requests-ii-who-has-the-most-friends/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/friend-requests-ii-who-has-the-most-friends/submissions/1555864779/

# Write your MySQL query statement below
WITH cte AS (
SELECT DISTINCT requester_id AS id, accepter_id
FROM RequestAccepted

UNION ALL

SELECT DISTINCT accepter_id AS id, requester_id
FROM RequestAccepted)

SELECT id, count(*) AS num
FROM cte
GROUP BY id
ORDER BY num DESC
LIMIT 1;
