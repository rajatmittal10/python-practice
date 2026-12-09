import os
from dotenv import load_dotenv

load_dotenv()  # reads the .env file in the project root

import requests
from pandas.core.interchange.from_dataframe import primitive_column_to_ndarray
from twilio.rest import client

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
News_API_KEY = os.getenv("NEWS_API_KEY")
STOCK_API_KEY = os.getenv("STOCK_API_KEY")

## STEP 1: Use https://www.alphavantage.co/documentation/#daily
# When stock price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

# TODO 1. - Get yesterday's closing stock price.
stock_params = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "apikey": STOCK_API_KEY,
}

# ❌ Fixed variable name: changed `responses` to `response` to avoid conflict with `http.client.responses`
response = requests.get(STOCK_ENDPOINT, params=stock_params)
data = response.json()["Time Series (Daily)"]
data_list = [value for (key, value) in data.items()]
yesterday_data = data_list[0]
yesterday_closing_price = yesterday_data["4. close"]
print(yesterday_closing_price)

day_before_yesterday_price = data_list[1]
day_before_yesterday_closing_price = day_before_yesterday_price["4. close"]
print(day_before_yesterday_closing_price)

difference = abs(float(yesterday_closing_price) - float(day_before_yesterday_closing_price))
print(difference)

diff_perc = difference / float(day_before_yesterday_closing_price)
print(diff_perc)


if diff_perc > 0.05:
    news_params = {
        "apikey": News_API_KEY,
        "qInTitle": COMPANY_NAME
    }
    news_data = requests.get(NEWS_ENDPOINT, params=news_params)
    articles = news_data.json()["articles"]

    for article in articles[:3]:  # Show only top 3 articles
        print(f"Headline: {article['title']}")
        print(f"Brief: {article['description']}\n")
import requests

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
News_API_KEY = os.getenv("NEWS_API_KEY")
STOCK_API_KEY = os.getenv("STOCK_API_KEY")
TWILIO_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")

# --- Step 1: Get Stock Data ---
stock_params = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "apikey": STOCK_API_KEY,
}

response = requests.get(STOCK_ENDPOINT, params=stock_params)
data = response.json()["Time Series (Daily)"]
data_list = [value for (key, value) in data.items()]

yesterday_data = data_list[0]
yesterday_closing_price = float(yesterday_data["4. close"])

day_before_data = data_list[1]
day_before_closing_price = float(day_before_data["4. close"])

# --- Step 2: Calculate Price Difference ---
difference = abs(yesterday_closing_price - day_before_closing_price)
diff_percent = difference / day_before_closing_price
print(f"Price Change: {diff_percent*100:.2f}%")

# --- Step 3: Get News if change > 5% ---
if diff_percent < 0.05:
    news_params = {
        "apikey": News_API_KEY,
        "q": COMPANY_NAME,  # Broader search than qInTitle
    }

    news_response = requests.get(NEWS_ENDPOINT, params=news_params)
    news_data = news_response.json()
import requests

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
News_API_KEY = os.getenv("NEWS_API_KEY")
STOCK_API_KEY = os.getenv("STOCK_API_KEY")

# --- Step 1: Get Stock Data ---
stock_params = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "apikey": STOCK_API_KEY,
}

response = requests.get(STOCK_ENDPOINT, params=stock_params)
data = response.json()["Time Series (Daily)"]
data_list = [value for (key, value) in data.items()]

yesterday_data = data_list[0]
yesterday_closing_price = float(yesterday_data["4. close"])

day_before_data = data_list[1]
day_before_closing_price = float(day_before_data["4. close"])

# --- Step 2: Calculate Price Difference ---
difference = abs(yesterday_closing_price - day_before_closing_price)
diff_percent = difference / day_before_closing_price
print(f"Price Change: {diff_percent*100:.2f}%")

# --- Step 3: Get News if change > 5% ---
if diff_percent > 0.05:
    news_params = {
        "apikey": News_API_KEY,
        "q": COMPANY_NAME,  # Broader search than qInTitle
    }

    news_response = requests.get(NEWS_ENDPOINT, params=news_params)
    news_data = news_response.json()

    articles = news_data.get("articles", [])
    print(f"Found {len(articles)} articles.\n")

    for article in articles[:3]:  # Print top 3 news
        print(f"Headline: {article['title']}")
        print(f"Brief: {article['description']}\n")
    client =client(TWILIO_SID,TWILIO_AUTH_TOKEN)
    