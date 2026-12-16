-- Problem: 1693. Daily Leads and Partners
-- Link: https://leetcode.com/problems/daily-leads-and-partners/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/daily-leads-and-partners/submissions/890223679/

# Write your MySQL query statement below
select date_id, make_name, count(distinct(lead_id)) as unique_leads, count(distinct(partner_id)) as unique_partners from DailySales  group by date_id , make_name;
