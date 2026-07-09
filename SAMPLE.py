import requests
from bs4 import BeautifulSoup

def fetch_threat_news():
    url = "https://thehackernews.com/"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Extract headline elements
        headlines = soup.find_all(["h2", "h3"])

        print("=" * 60)
        print("      Latest Cybersecurity Threat Intelligence")
        print("=" * 60)

        count = 0

        for headline in headlines:
            title = headline.get_text(strip=True)

            if len(title) > 15:
                count += 1
                print(f"{count}. {title}")

            if count == 10:
                break

        if count == 0:
            print("No headlines found.")

    except requests.exceptions.RequestException as e:
        print("Error:", e)

if __name__ == "__main__":
    fetch_threat_news()