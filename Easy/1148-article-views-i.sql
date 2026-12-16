-- Problem: 1148. Article Views I
-- Link: https://leetcode.com/problems/article-views-i/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/article-views-i/submissions/888803287/

# Write your MySQL query statement below
select distinct(author_id) as id from Views where author_id = viewer_id
order by author_id;
