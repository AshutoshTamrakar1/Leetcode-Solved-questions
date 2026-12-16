-- Problem: 1683. Invalid Tweets
-- Link: https://leetcode.com/problems/invalid-tweets/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/invalid-tweets/submissions/1488689415/

# Write your MySQL query statement below
select tweet_id
from tweets
where length(content) > 15;
