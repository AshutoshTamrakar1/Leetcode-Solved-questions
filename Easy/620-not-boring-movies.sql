-- Problem: 620. Not Boring Movies
-- Link: https://leetcode.com/problems/not-boring-movies/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/not-boring-movies/submissions/1524143045/

# Write your MySQL query statement below
SELECT id, movie, description, rating
FROM cinema
WHERE id % 2 != 0
AND description != 'boring'
ORDER BY rating DESC;
