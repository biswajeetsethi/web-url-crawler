"""
Website URL Crawler
--------------------
This script crawls a website (staying within the same domain),
collects every URL it can find, and saves the results to an Excel file.

HOW TO USE:
1. Change the START_URL below to the website you want to crawl.
2. Change MAX_PAGES if you want to crawl more or fewer pages (higher = slower).
3. Run this file (see instructions given in chat).
4. Find "found_urls.xlsx" in the same folder when it's done.
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import pandas as pd
import time

# ------------------ SETTINGS (edit these) ------------------
START_URL = "https://care.icare.nsw.gov.au"   # <-- change this to the site you want to crawl
MAX_PAGES = 2000                    # <-- max number of pages to visit (safety limit)
DELAY_SECONDS = 0.5                 # <-- pause between requests (be polite to the server)
OUTPUT_FILE = "found_urls.xlsx"
# -------------------------------------------------------------


def get_domain(url):
    """Return the domain, treating 'www.example.com' and 'example.com' as
    the same domain, but keeping real subdomains (e.g. 'careers.example.com')
    as different domains."""
    netloc = urlparse(url).netloc.lower()
    if netloc.startswith("www."):
        netloc = netloc[4:]
    return netloc


def crawl(start_url, max_pages):
    domain = get_domain(start_url)
    visited = set()
    to_visit = [start_url]
    all_links_found = set()

    while to_visit and len(visited) < max_pages:
        url = to_visit.pop(0)

        if url in visited:
            continue

        print(f"Crawling ({len(visited)+1}/{max_pages}): {url}")

        try:
            response = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
            visited.add(url)
        except requests.RequestException as e:
            print(f"  Failed to fetch {url}: {e}")
            visited.add(url)
            continue

        if response.status_code != 200:
            continue

        content_type = response.headers.get("Content-Type", "")
        if "text/html" not in content_type:
            continue

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup.find_all("a", href=True):
            href = tag["href"]
            full_url = urljoin(url, href)
            full_url = full_url.split("#")[0]  # strip fragment identifiers

            if not full_url.startswith("http"):
                continue

            all_links_found.add(full_url)

            # Only queue up pages on the same domain to keep crawling
            if get_domain(full_url) == domain and full_url not in visited and full_url not in to_visit:
                to_visit.append(full_url)

        time.sleep(DELAY_SECONDS)

    return all_links_found


def main():
    print(f"Starting crawl at: {START_URL}")
    urls = crawl(START_URL, MAX_PAGES)

    df = pd.DataFrame(sorted(urls), columns=["URL"])
    df.to_excel(OUTPUT_FILE, index=False)

    print(f"\nDone! Found {len(urls)} unique URLs.")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()