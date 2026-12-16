-- Problem: 1890. The Latest Login in 2020
-- Link: https://leetcode.com/problems/the-latest-login-in-2020/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/the-latest-login-in-2020/submissions/890738613/

# Write your MySQL query statement below
select user_id, max(time_stamp) as last_stamp from Logins where year(time_stamp) =2020 group by user_id;
