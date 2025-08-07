import requests
from bs4 import BeautifulSoup

URL = 'https://www.bbc.com/news'  # You can change this to another news site
response = requests.get(URL)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    headlines = soup.find_all('h3')  # Change tag based on site structure

    with open('headlines.txt', 'w', encoding='utf-8') as file:
        for headline in headlines:
            text = headline.get_text(strip=True)
            if text:
                file.write(text + '\n')

    print("✅ Headlines saved to 'headlines.txt'")
else:
    print(f"❌ Failed to fetch the webpage. Status code: {response.status_code}")
