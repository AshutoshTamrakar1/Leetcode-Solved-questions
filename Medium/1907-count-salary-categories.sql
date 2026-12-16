-- Problem: 1907. Count Salary Categories
-- Link: https://leetcode.com/problems/count-salary-categories/
-- Difficulty: Medium
-- Language: MySQL
-- Submission: https://leetcode.com/problems/count-salary-categories/submissions/1543847216/

# Write your MySQL query statement below
WITH categories AS (
    SELECT 'Low Salary' AS category
    UNION ALL
    SELECT 'Average Salary'
    UNION ALL
    SELECT 'High Salary'
),
counts AS (
    SELECT 
        CASE 
            WHEN income < 20000 THEN 'Low Salary'
            WHEN income BETWEEN 20000 AND 50000 THEN 'Average Salary'
            ELSE 'High Salary'
        END AS category, 
        COUNT(account_id) AS accounts_count
    FROM accounts
    GROUP BY category
)
SELECT 
    categories.category, 
    COALESCE(counts.accounts_count, 0) AS accounts_count
FROM categories
LEFT JOIN counts ON categories.category = counts.category;
