-- Problem: 1251. Average Selling Price
-- Link: https://leetcode.com/problems/average-selling-price/
-- Difficulty: Easy
-- Language: MySQL
-- Submission: https://leetcode.com/problems/average-selling-price/submissions/1524180978/

WITH cte AS (
    SELECT 
        a.product_id, 
        ROUND(
            CASE 
                WHEN SUM(b.units) IS NULL OR SUM(b.units) = 0 THEN 0 
                ELSE SUM(b.units * a.price) / SUM(b.units) 
            END, 2
        ) AS average_price
    FROM 
        Prices a 
    LEFT JOIN 
        UnitsSold b
    ON 
        a.product_id = b.product_id
    AND 
        b.purchase_date BETWEEN a.start_date AND a.end_date
    GROUP BY 
        a.product_id
)

SELECT * FROM cte

UNION

SELECT 
    product_id, 
    0 AS average_price
FROM 
    Prices
WHERE 
    product_id NOT IN (SELECT product_id FROM UnitsSold);
