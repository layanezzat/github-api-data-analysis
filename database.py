import sqlite3
import pandas as pd

df = pd.read_csv("github_projects.csv")

conn = sqlite3.connect("github_projects.db")

df.to_sql("repositories", conn, if_exists="replace", index=False)

print("Database created successfully!")
