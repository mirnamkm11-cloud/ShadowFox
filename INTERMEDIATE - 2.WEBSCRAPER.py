import requests
from bs4 import BeautifulSoup
import csv

def scrape_quotes():
    url = "http://quotes.toscrape.com/"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises error for bad status codes

        soup = BeautifulSoup(response.text, "html.parser")
        quotes_data = []

        quotes = soup.find_all("div", class_="quote")

        for quote in quotes:
            text = quote.find("span", class_="text").get_text()
            author = quote.find("small", class_="author").get_text()
            tags = [tag.get_text() for tag in quote.find_all("a", class_="tag")]

            quotes_data.append({
                "Quote": text,
                "Author": author,
                "Tags": ", ".join(tags)
            })

        # Save data to CSV
        with open("quotes_data.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["Quote", "Author", "Tags"])
            writer.writeheader()
            writer.writerows(quotes_data)

        print("Data scraped successfully and saved to quotes_data.csv")

    except requests.exceptions.RequestException as e:
        print("Error while fetching the webpage:", e)
    except Exception as e:
        print("An unexpected error occurred:", e)

scrape_quotes()
