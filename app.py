# ---------------------- Imports -------------------------
import requests
from dotenv import load_dotenv
import os

# --------------------- load .env ------------------------
load_dotenv()

# --------------------- class ---------------------------


class NewsReader:

    def __init__(self):
        self.api_key = os.getenv("API_KEY")
        self.base_url = "https://newsapi.org/v2/top-headlines"

    def get_news(self):

        params = {
            "country": "us",
            "apiKey": self.api_key
        }

        response = requests.get(self.base_url, params=params)

        if response.status_code != 200:
            print("❌ Error Fetching News")
            return None

        return response.json()

    def display_news(self, data):

        print("📰 TOP NEWS HEADLINES")
        print("-" * 40)

        articles = data["articles"]

        for i, article in enumerate(articles[:5], start=1):
            print(f"{i}. {article['title']}")

        print("-" * 40)

    def start_app(self):

        data = self.get_news()

        if data:
            self.display_news(data)


# -------------------- Run -----------------------------
app = NewsReader()
app.start_app()
