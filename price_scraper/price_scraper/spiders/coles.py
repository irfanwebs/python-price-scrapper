import scrapy
import json
import re
from datetime import datetime

class ColesSpider(scrapy.Spider):
  name = "coles"
  allowed_domains = ["coles.com.au"]

  # Specific vegetable category
  start_urls = [
    "https://www.coles.com.au/browse/fruit-vegetables/vegetables"
  ]

  custom_settings = {
    "FEEDS": {
      "data/coles_%(time)s.json": {
        "format": "json",
        "overwrite": False
      }
    },
    "USER_AGENT": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    "ROBOTSTXT_OBEY": True,
    "DOWNLOAD_DELAY": 2
  }

  def parse(self, response):
    """Parse product listing page"""

    for product in response.css('section[data-testid="product-tile"]'):
      # Get product name from the link
      name = product.css('h2.product__title::text').get()

      # Get price from the pricing section
      price_text = product.css('span[data-testid="product-pricing"]::text').get()

      # Get unit price
      unit_price = product.css('div.price__calculation_method::text').get()

      # Get product URL
      url = product.css('a.product__link::attr(href)').get()

      
      yield {
        "name": name.strip() if name else None,
        "price": price_text.strip() if price_text else None,
        "price_numeric": self.extract_price(price_text),
        "unit_price": unit_price.strip() if unit_price else None,
        "category": "vegetables",
        "url": response.urljoin(url) if url else None,
        "scraped_at": datetime.now().isoformat(),
        "retailer": "coles"
      }
    
    # Pagination if exists
    next_page = response.css("a[aria-label='Next page']::attr(href)").get()
    if next_page:
      yield response.follow(next_page, self.parse)

  def extract_price(self, price_string):
    """Extract numerice price from string like '$3.50'"""
    if price_string:
      # Remove $ and any whitespace, then convert to float
      match = re.search(r'\$?(\d+\.?\d*)', price_string)
      if match:
        return float(match.group(1))
    return None