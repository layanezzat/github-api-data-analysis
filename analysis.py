query = """
SELECT name, stars
FROM repositories
ORDER BY stars DESC
LIMIT 10;
"""

pd.read_sql_query(query, conn)
