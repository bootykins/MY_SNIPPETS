import requests
from bs4 import BeautifulSoup
import pandas as pd
data = []

url = 'https://afd.calpoly.edu/web/sample-tables'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

print(soup)

tables = soup.find_all('table')

for table in tables:
    rows = table.find_all('tr')
    for row in rows:
        cols = row.find_all('td')
        cols = [ele.text.strip() for ele in cols]
        data.append(cols)
df = pd.DataFrame(data)

df.dropna(inplace=True)  # Drop missing values

df.to_csv('scraped_data2.csv', index=False)

