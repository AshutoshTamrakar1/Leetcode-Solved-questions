-- Problem: 196. Delete Duplicate Emails
-- Link: https://leetcode.com/problems/delete-duplicate-emails/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/delete-duplicate-emails/submissions/886890405/

# Please write a DELETE statement and DO NOT write a SELECT statement.
# Write your MySQL query statement below
DELETE P1 FROM PERSON P1, PERSON P2
WHERE P1.Email = p2.Email AND P1.Id>P2.Id ;
