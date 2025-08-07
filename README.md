# 📰 News Headline Scraper

This is a simple Python web scraper that extracts top headlines from a news website using `requests` and `BeautifulSoup`.

## 🔧 Tools Used
- Python 3
- requests
- beautifulsoup4

## 📌 How It Works
1. Sends an HTTP request to the news website (e.g., BBC)
2. Parses the HTML to extract `<h3>` headlines
3. Saves the headlines to `headlines.txt`

## 💻 How to Run

```bash
pip install requests beautifulsoup4
python news_scraper.py
