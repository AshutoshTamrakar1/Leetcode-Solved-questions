-- Problem: 1527. Patients With a Condition
-- Link: https://leetcode.com/problems/patients-with-a-condition/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/patients-with-a-condition/submissions/887577055/

# Write your MySQL query statement below
select patient_id,patient_name,conditions from Patients where conditions like '% DIAB1%' or conditions like 'DIAB1%';
