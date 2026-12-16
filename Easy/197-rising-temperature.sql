-- Problem: 197. Rising Temperature
-- Link: https://leetcode.com/problems/rising-temperature/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/rising-temperature/submissions/889467494/

# Write your MySQL query statement below
select w1.id from Weather w1,Weather w2 where datediff(w1.recordDate,w2.recordDate)= 1 and w1.temperature > w2.temperature;
