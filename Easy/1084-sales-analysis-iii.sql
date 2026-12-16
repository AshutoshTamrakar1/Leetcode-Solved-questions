-- Problem: 1084. Sales Analysis III
-- Link: https://leetcode.com/problems/sales-analysis-iii/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/sales-analysis-iii/submissions/892234162/

# Write your MySQL query statement below
select distinct p.product_id,p.product_name from Product p left join Sales s
on p.product_id = s.product_id where s.sale_date between '2019-01-01' and '2019-03-31'
and p.product_id not in (select distinct product_id from Sales where sale_date > '2019-03-31' or sale_date < '2019-01-01');
