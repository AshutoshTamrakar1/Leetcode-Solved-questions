-- Problem: 1407. Top Travellers
-- Link: https://leetcode.com/problems/top-travellers/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/top-travellers/submissions/891364069/

# Write your MySQL query statement below
select name, sum(if(distance is NULL,0,distance)) as travelled_distance from Users left join Rides
on Users.id = Rides.user_id group by user_id
order by travelled_distance desc,name;
