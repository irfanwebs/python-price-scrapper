# Retail Price Scraper

A Python web scraper built with Scrapy to extract data and price comparison capabilities for retail analytics.

## What This Does

Scrapes product data from multiple sources, extracts pricing information, and performs fuzzy matching to compare products across retailers.

## Tech Stack

- Python 3.13
- Scrapy 2.14
- Pandas for data analysis
- FuzzyWuzzy for text matching

## Quick Start

```bash
# Clone and setup
git clone git@github.com:irfanwebs/python-price-scrapper.git
cd shopgrok-scraper-demo
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run scrapers
cd price_scraper
scrapy crawl books    # ~1000 products
scrapy crawl coles    # ~48 products from Coles AU

# Analyze data
cd ..
python3 analyze.py
```
