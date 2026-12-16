-- Problem: 595. Big Countries
-- Link: https://leetcode.com/problems/big-countries/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/big-countries/submissions/886424139/

# Write your MySQL query statement below
select name, population, area from World
where population >= 25000000 or area >= 3000000;
