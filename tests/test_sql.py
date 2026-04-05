from app.tools.sql_executor import run_sql

query = """
SELECT city, AVG(foot_traffic) as avg_traffic
FROM stores
WHERE industry = 5441
AND brand != 'See’s Candies'
GROUP BY city
ORDER BY avg_traffic DESC
LIMIT 5;
"""

result = run_sql(query)

print(result)