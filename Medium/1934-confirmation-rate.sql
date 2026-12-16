-- Problem: 1934. Confirmation Rate
-- Link: https://leetcode.com/problems/confirmation-rate/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/confirmation-rate/submissions/1445979072/

WITH cnf_count AS (
    SELECT 
        s.user_id, 
        COUNT(c.user_id) AS confirmed_count
    FROM 
        signups s 
    LEFT JOIN 
        confirmations c 
    ON 
        s.user_id = c.user_id 
        AND c.action = 'confirmed'
    GROUP BY 
        s.user_id
),
total_count AS (
    SELECT 
        s.user_id, 
        COUNT(c.user_id) AS total_count
    FROM 
        signups s 
    LEFT JOIN 
        confirmations c 
    ON 
        s.user_id = c.user_id
    GROUP BY 
        s.user_id
)

SELECT 
    c.user_id, 
    ROUND(COALESCE(c.confirmed_count, 0) / COALESCE(NULLIF(t.total_count, 0), 1), 2) AS confirmation_rate
FROM 
    cnf_count c
JOIN 
    total_count t 
ON 
    c.user_id = t.user_id
ORDER BY
    c.user_id;
