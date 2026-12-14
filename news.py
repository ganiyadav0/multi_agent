import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("NEWS_API_KEY")


def fetch_news():

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": "Indian stock market",
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 5,
        "apiKey": api_key
    }

    response = requests.get(url, params=params, timeout=20)

    response.raise_for_status()

    data = response.json()

    return data["articles"]


if __name__ == "__main__":
    articles = fetch_news()

    for article in articles:
        print(article["title"])