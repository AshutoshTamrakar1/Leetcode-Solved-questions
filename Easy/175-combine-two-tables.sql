-- Problem: 175. Combine Two Tables
-- Link: https://leetcode.com/problems/combine-two-tables/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/combine-two-tables/submissions/888793832/

# Write your MySQL query statement below
select firstname,lastname, city, state from Person left join Address on Person.personId = Address.personId;
