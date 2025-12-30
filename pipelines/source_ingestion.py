import yfinance as yf #yahoo finance client
import json 
from datetime import datetime
from pathlib import Path
import os
import requests
from dotenv import load_dotenv
from bs4 import BeautifulSoup #html parsing

load_dotenv()

# ensure raw data dir exists
RAW_PATH = Path("data/raw")
RAW_PATH.mkdir(parents=True, exist_ok=True)

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def fetch_yahoo_data(ticker="^NSEI"):
    import pandas as pd

    data = yf.download(ticker, period="1mo", interval="1d", progress=False)

    if data.empty:
        print(":( Yahoo Finance returned empty data")
        return

    # 1Flatten column names safely
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = ['_'.join(col).strip() for col in data.columns]
    else:
        data.columns = [str(col) for col in data.columns]

    data.reset_index(inplace=True)

    # 2Convert all values to JSON-safe
    records = []
    for _, row in data.iterrows():
        clean_row = {}
        for key, value in row.items():
            if pd.isna(value):
                clean_value = None
            elif isinstance(value, (pd.Timestamp,)):
                clean_value = value.isoformat()
            elif hasattr(value, "item"):
                clean_value = value.item()
            else:
                clean_value = value
            clean_row[str(key)] = clean_value
        records.append(clean_row)

    file_path = RAW_PATH / "yahoo_market.json"

    with open(file_path, "w") as f:
        json.dump({
            "source": "Yahoo Finance",
            "weight": 0.45,
            "fetched_at": datetime.utcnow().isoformat(),
            "records": records
        }, f, indent=2)

    print("Yahoo Finance data saved")

def fetch_news():
    if not NEWS_API_KEY:
        raise ValueError("NEWS_API_KEY not found in .env file")

    url = (
        "https://newsapi.org/v2/everything?"
        "q=finance&language=en&pageSize=50&sortBy=publishedAt&apiKey=" + NEWS_API_KEY
    )

    response = requests.get(url, timeout=20)
    response.raise_for_status()
    data = response.json()

    file_path = RAW_PATH / "newsapi_finance.json"
    
    with open(file_path, "w") as f:
        json.dump({
            "source": "NewsAPI",
            "weight": 0.85,
            "fetched_at": datetime.utcnow().isoformat(),
            "articles": data.get("articles", [])
        }, f, indent=2)

    print("NewsAPI data saved")

def save_html_from_url(url, filename):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Connection": "keep-alive",
        "Referer": "https://www.google.com"
    }

    try:
        response = requests.get(url, headers=headers, timeout=25)

        if response.status_code != 200:
            print(f" Skipped HTML fetch ({response.status_code}): {url}")
            return

        soup = BeautifulSoup(response.text, "html.parser")
        file_path = RAW_PATH / filename

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(str(soup))

        print(f" HTML saved: {filename}")

    except Exception as e:
        print(f"HTML fetch failed: {e}")
def fetch_financial_news_html():
    url = "https://www.ft.com/world/asia-pacific"
    filename = "ft_asia.html"

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9"
    }

    try:
        response = requests.get(url, headers=headers, timeout=20)
        response.raise_for_status()

        file_path = RAW_PATH / filename
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(response.text)

        print("Financial Times HTML saved")

    except Exception as e:
        print(f"FT fetch failed: {e}")
