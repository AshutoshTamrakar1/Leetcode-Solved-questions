-- Problem: 585. Investments in 2016
-- Link: https://leetcode.com/problems/investments-in-2016/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/investments-in-2016/submissions/1556938972/

# Write your MySQL query statement below
SELECT ROUND(SUM(tiv_2016),2) AS tiv_2016
FROM insurance
WHERE tiv_2015 IN
(SELECT tiv_2015
FROM insurance
GROUP BY tiv_2015
HAVING COUNT(tiv_2015) >1)
AND CONCAT(lat,lon) NOT IN
(SELECT CONCAT(lat,lon) FROM insurance
GROUP BY lat,lon HAVING COUNT(CONCAT(lat,lon))>1)
