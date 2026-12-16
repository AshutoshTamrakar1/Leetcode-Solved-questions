-- Problem: 183. Customers Who Never Order
-- Link: https://leetcode.com/problems/customers-who-never-order/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/customers-who-never-order/submissions/886432846/

# Write your MySQL query statement below
select name as Customers
from Customers
where id NOT IN(select customerId from Orders);
