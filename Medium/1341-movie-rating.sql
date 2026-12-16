-- Problem: 1341. Movie Rating
-- Link: https://leetcode.com/problems/movie-rating/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/movie-rating/submissions/1554947073/

# Write your MySQL query statement below
-- Find the user who has rated the greatest number of movies
WITH UserRatings AS (
    SELECT u.name AS results
    FROM movierating r 
    JOIN users u ON u.user_id = r.user_id
    GROUP BY u.name
    ORDER BY COUNT(r.rating) DESC, u.name ASC
    LIMIT 1
),
-- Find the movie with the highest average rating in February 2020
MovieRatings AS (
    SELECT m.title AS results
    FROM movies m
    JOIN movierating r ON m.movie_id = r.movie_id
    WHERE YEAR(r.created_at) = 2020 AND MONTH(r.created_at) = 2
    GROUP BY m.title
    ORDER BY AVG(r.rating) DESC, m.title ASC
    LIMIT 1
)
-- Combine the results
SELECT results FROM UserRatings
UNION ALL
SELECT results FROM MovieRatings;
