# 🕷️ Python URL Crawler

A Python-based web crawler that starts from a given URL, discovers links across a website, and reports on each page it finds. Built for [site discovery / broken-link detection / QA automation].

## Features
- 🔍 Crawls pages recursively up to a configurable depth
- 🌐 Optional same-domain restriction
- ♻️ Skips duplicate and already-visited URLs
- 📶 Records HTTP status code and response time per URL
- 🤖 Respects robots.txt and supports request delays
- 📤 Exports results to CSV / JSON

## Tech Stack
Python 3.x • requests • BeautifulSoup4

## Getting Started
```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
pip install -r requirements.txt
python crawler.py --url https://example.com --depth 2 --output results.csv
```

## Example Output
| URL | Status | Response Time |
|---|---|---|
| https://example.com/ | 200 | 0.42s |
| https://example.com/old-page | 404 | 0.31s |

## Limitations
- Does not render JavaScript-heavy pages
- Does not crawl pages behind a login

## Responsible Use
Only crawl websites you own or have permission to test, and follow each site's robots.txt and terms of use.
