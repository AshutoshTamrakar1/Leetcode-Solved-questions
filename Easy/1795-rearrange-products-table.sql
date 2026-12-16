-- Problem: 1795. Rearrange Products Table
-- Link: https://leetcode.com/problems/rearrange-products-table/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/rearrange-products-table/submissions/888153605/

# Write your MySQL query statement below
select product_id,'store1' as store, store1 as price from Products where store1 is NOT NULL
union
select product_id,'store2' as store, store2 as price from Products where store2 is NOT NULL
union
select product_id,'store3' as store, store3 as price from Products where store3 is NOT NULL;
