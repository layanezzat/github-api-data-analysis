import requests
import pandas as pd

url = "https://api.github.com/search/repositories?q=machine+learning&sort=stars&order=desc&per_page=100"

response = requests.get(url)

data = response.json()

repositories = data["items"]

df = pd.json_normalize(repositories)
print(df.head())
print("Number of repositories:", len(df))
