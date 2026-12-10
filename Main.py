import json
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


def scrape_quotes():
    url = "https://toscrape.com"
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        quotes_data = []
        for quote_block in soup.find_all("div", class_="quote"):
            text = quote_block.find("span", class_="text").get_text(strip=True)
            author = quote_block.find("small", class_="author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in quote_block.find_all("a", class_="tag")]
            quotes_data.append({
                "quote": text,
                "author": author,
                "tags": tags
            })

        return quotes_data
    except requests.exceptions.RequestException as e:
        print(f"\n[Network Error] Could not fetch quotes: {e}")
        return []


def scrape_tech_headlines():
    url = "https://ycombinator.com"
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        headlines_data = []
        for idx, item in enumerate(soup.select("span.titleline > a")[:15], start=1):
            title = item.get_text(strip=True)
            link = item.get("href", "")
            headlines_data.append({
                "rank": idx,
                "headline": title,
                "link": link
            })

        return headlines_data
    except requests.exceptions.RequestException as e:
        print(f"\n[Network Error] Could not fetch headlines: {e}")
        return []


def save_to_json(data, filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"[Saved] Data exported cleanly to {filename}")


def save_to_txt(data, filename, is_quotes=True):
    with open(filename, "w", encoding="utf-8") as f:
        for idx, item in enumerate(data, start=1):
            if is_quotes:
                f.write(f"{idx}. {item['quote']} — {item['author']} (Tags: {', '.join(item['tags'])})\n")
            else:
                f.write(f"{idx}. {item['headline']}\n   Link: {item['link']}\n")
    print(f"[Saved] Data exported cleanly to {filename}")


def main():
    print("==========================================")
    print("    WEB SCRAPER: HEADLINES & QUOTES       ")
    print("==========================================")

    while True:
        print("\n1. Scrape Inspirational Quotes (Save to JSON & TXT)")
        print("2. Scrape Latest Tech Headlines (Save to JSON & TXT)")
        print("3. Exit")

        choice = input("\nChoose an option (1-3): ").strip()

        if choice == "1":
            print("\nFetching quotes...")
            quotes = scrape_quotes()
            if quotes:
                for idx, q in enumerate(quotes[:5], start=1):
                    print(f"  {idx}. {q['quote']} — {q['author']}")
                print(f"\nTotal quotes scraped: {len(quotes)}")
                save_to_json(quotes, "quotes.json")
                save_to_txt(quotes, "quotes.txt", is_quotes=True)

        elif choice == "2":
            print("\nFetching latest tech headlines...")
            headlines = scrape_tech_headlines()
            if headlines:
                for h in headlines[:5]:
                    print(f"  {h['rank']}. {h['headline']}")
                print(f"\nTotal headlines scraped: {len(headlines)}")
                save_to_json(headlines, "headlines.json")
                save_to_txt(headlines, "headlines.txt", is_quotes=False)

        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
  
