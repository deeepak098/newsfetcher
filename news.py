import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("API_KEY")



# Take user input
keyword = input("Enter a keyword to search news: ")

# Build API URL
url = "https://newsapi.org/v2/everything"

# Parameters for the API request
params = {
    "q": keyword,
    "apiKey": api_key,
    "language": "en",
    "pageSize": 5,
    "sortBy": "publishedAt"
}

try:
    # Send GET request
    response = requests.get(url, params=params)

    # Raise an error for bad HTTP responses
    response.raise_for_status()

    # Convert JSON response to Python dictionary
    data = response.json()

    # Check API status
    if data["status"] != "ok":
        print("Error:", data.get("message", "Something went wrong."))
        exit()

    articles = data["articles"]

    if len(articles) == 0:
        print(f"\nNo news found for '{keyword}'.")
    else:
        print(f"\nTop {len(articles)} news headlines for '{keyword}':\n")

        for index, article in enumerate(articles, start=1):
            title = article.get("title", "No Title")
            source = article.get("source", {}).get("name", "Unknown Source")
            published = article.get("publishedAt", "N/A")
            link = article.get("url", "No URL")

            print(f"{index}. {title}")
            print(f"   Source    : {source}")
            print(f"   Published : {published}")
            print(f"   Read More : {link}")
            print("-" * 70)

except requests.exceptions.RequestException as e:
    print("Network Error:", e)

except Exception as e:
    print("Something went wrong:", e)