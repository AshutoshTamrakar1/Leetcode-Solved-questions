-- Problem: 607. Sales Person
-- Link: https://leetcode.com/problems/sales-person/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/sales-person/submissions/889476216/

# Write your MySQL query statement below
select name from SalesPerson  where sales_id not in (select sales_id from Orders 
where  com_id = (select com_id from company
where name = 'RED'));
