-- Problem: 586. Customer Placing the Largest Number of Orders
-- Link: https://leetcode.com/problems/customer-placing-the-largest-number-of-orders/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/customer-placing-the-largest-number-of-orders/submissions/890730262/

# Write your MySQL query statement below
select  customer_number from Orders group by customer_number order by count(order_number) desc limit 1;
