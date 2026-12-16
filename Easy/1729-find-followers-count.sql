-- Problem: 1729. Find Followers Count
-- Link: https://leetcode.com/problems/find-followers-count/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/find-followers-count/submissions/890227739/

# Write your MySQL query statement below
select distinct(user_id), count(user_id) as followers_count from Followers group by user_id order by user_id;
