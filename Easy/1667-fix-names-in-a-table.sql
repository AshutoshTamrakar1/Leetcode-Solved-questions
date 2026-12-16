-- Problem: 1667. Fix Names in a Table
-- Link: https://leetcode.com/problems/fix-names-in-a-table/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/fix-names-in-a-table/submissions/887562378/

# Write your MySQL query statement below
select user_id,concat(upper(substr(name,1,1)),lower(substr(name,2,length(name)))) as name from Users order by user_id
