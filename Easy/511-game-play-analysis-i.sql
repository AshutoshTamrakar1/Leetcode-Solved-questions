-- Problem: 511. Game Play Analysis I
-- Link: https://leetcode.com/problems/game-play-analysis-i/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/game-play-analysis-i/submissions/890732977/

# Write your MySQL query statement below
select player_id, min(event_date) as first_login from Activity group by player_id;
