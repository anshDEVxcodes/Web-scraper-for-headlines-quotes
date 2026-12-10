# Web Scraper for Headlines & Quotes

A Python command-line web scraper built with `requests` and `BeautifulSoup` that extracts live tech headlines and inspirational quotes and exports them into clean `.json` and `.txt` files.

## Features
- **Quotes Scraper:** Extracts quote text, author names, and tags from `https://toscrape.com`.
- **Tech Headlines Scraper:** Collects top tech news titles and article links from Hacker News.
- **Clean File Export:** Automatically formats and saves extracted data into both structured `.json` and readable `.txt` files.
- **Reliable HTTP Handling:** Uses custom headers, request timeouts, and error handling.

## How to Run

1. **Clone or download the repository:**
   ```bash
   git clone https://github.com
   ```
2. **Navigate to the project folder:**
   ```bash
   cd web-scraper-headlines-quotes
   ```
3. **Install required libraries:**
   ```bash
   pip install requests beautifulsoup4
   ```
4. **Run the script:**
   ```bash
   python main.py
   ```

## Requirements
- Python 3.x
- `requests`
- `beautifulsoup4`
- 
