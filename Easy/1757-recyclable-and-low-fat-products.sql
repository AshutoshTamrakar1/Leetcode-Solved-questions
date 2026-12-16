-- Problem: 1757. Recyclable and Low Fat Products
-- Link: https://leetcode.com/problems/recyclable-and-low-fat-products/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/recyclable-and-low-fat-products/submissions/886425222/

# Write your MySQL query statement below
select product_id from Products
where low_fats = "Y" and recyclable = "Y";
