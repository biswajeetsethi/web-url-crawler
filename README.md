# Website URL Crawler

A Python-based website crawler that follows links within the same domain and exports every discovered URL to an Excel spreadsheet.

The crawler starts from a configured URL, visits pages in a breadth-first queue, extracts links from HTML pages, and excludes other domains. It is intended for auditing website URLs and generating a simple crawl inventory.

## Crawling Results

The crawler supports configurable page limits and request delays. Results are exported as a sorted list of unique URLs in `found_urls.xlsx`.

## Features

- Crawls from a configurable starting URL.
- Keeps crawling within the same domain.
- Treats `www.example.com` and `example.com` as the same domain.
- Removes URL fragments such as `#section`.
- Deduplicates discovered URLs.
- Limits the number of visited pages.
- Uses a polite delay between requests.
- Exports the results to an Excel workbook.
- Handles request failures and ignores non-HTML responses.

## Setup

### Prerequisites

- Python 3.8 or later
- Internet access
- `requests`
- `beautifulsoup4`
- `pandas`
- `openpyxl`

### Installation

1. Clone or download this repository.

2. Navigate to the project directory:

   ```powershell
   cd d:\Project\web-url-crawler
   ```

3. Install the required Python packages:

   ```powershell
   pip install requests beautifulsoup4 pandas openpyxl
   ```

### Configuration

Edit the settings at the top of `url_crawler.py`:

```python
START_URL = "https://care.icare.nsw.gov.au"
MAX_PAGES = 2000
DELAY_SECONDS = 0.5
OUTPUT_FILE = "found_urls.xlsx"
```

- `START_URL`: Website address where crawling begins.
- `MAX_PAGES`: Maximum number of pages to visit.
- `DELAY_SECONDS`: Delay between requests.
- `OUTPUT_FILE`: Name of the generated Excel file.

## Usage

Run the crawler with:

```powershell
python url_crawler.py
```

The crawler prints its progress in the terminal and creates `found_urls.xlsx` in the project directory. The workbook contains one column:

| URL |
| --- |
| https://example.com/page |

## Project Structure

```text
web-url-crawler/
|-- url_crawler.py
|-- found_urls.xlsx
|-- providerportal_found_urls.xlsx
|-- static_found_urls.xlsx
|-- providerportal_crawl_log.txt
|-- static_crawl_log.txt
`-- web-crawler-main/
    `-- Reference crawler implementation
```

## Responsible Crawling

Only crawl websites you are authorised to crawl. Respect the site's terms of use, `robots.txt` policy, rate limits, and server capacity. This script does not manage authentication or bypass access controls.

## Contributing

Contributions, bug reports, and feature requests are welcome. Before submitting changes, test them against a small `MAX_PAGES` value and a website you are permitted to crawl.

## Author

Bish (Biswajeet) 

## Reference

This project is based on the web crawler reference implementation in `web-crawler-main/README.md`, originally documented by Amin Dziri in [Web-Crawler](https://github.com/amndzdzdz/Web-Crawler).
