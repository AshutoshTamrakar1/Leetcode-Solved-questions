-- Problem: 1517. Find Users With Valid E-Mails
-- Link: https://leetcode.com/problems/find-users-with-valid-e-mails/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/find-users-with-valid-e-mails/submissions/1543837828/

# Write your MySQL query statement below
select * from Users where right(mail, 13) like "@leetcode.com" and left(mail, length(mail)-13) rlike '^[A-Za-z][A-Za-z0-9._-]*$'
