-- Problem: 1741. Find Total Time Spent by Each Employee
-- Link: https://leetcode.com/problems/find-total-time-spent-by-each-employee/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/find-total-time-spent-by-each-employee/submissions/890740511/

# Write your MySQL query statement below
select event_day as day, emp_id, sum(out_time - in_time) as total_time from Employees group by event_day,emp_id;
