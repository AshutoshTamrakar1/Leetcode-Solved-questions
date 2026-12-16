-- Problem: 1393. Capital Gain/Loss
-- Link: https://leetcode.com/problems/capital-gainloss/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/capital-gainloss/submissions/891354598/

# Write your MySQL query statement below
select stock_name, sum(case
when operation = 'Buy' then -price 
when operation = 'Sell' then price
end) as capital_gain_loss from Stocks
group by stock_name;
