-- Problem: 550. Game Play Analysis IV
-- Link: https://leetcode.com/problems/game-play-analysis-iv/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/game-play-analysis-iv/submissions/1529933121/

# Write your MySQL query statement below
WITH first_login AS (
    SELECT 
        player_id, 
        MIN(event_date) AS first_login_date
    FROM 
        activity
    GROUP BY 
        player_id
),
next_day_login AS (
    SELECT 
        a.player_id,
        a.event_date,
        f.first_login_date
    FROM 
        activity a
    JOIN 
        first_login f
    ON 
        a.player_id = f.player_id
    WHERE 
        a.event_date = DATE_ADD(f.first_login_date, INTERVAL 1 DAY)
)

SELECT 
    ROUND(COUNT(DISTINCT next_day_login.player_id) * 1.0 / COUNT(DISTINCT first_login.player_id), 2) AS fraction 
FROM 
    first_login
LEFT JOIN 
    next_day_login
ON 
    first_login.player_id = next_day_login.player_id;
