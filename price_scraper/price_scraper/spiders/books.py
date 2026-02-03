import scrapy
import json
from datetime import datetime


class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com"]

    custom_settings = {
        "FEEDS": {
            "data/books_%(time)s.json": {
                "format": "json",
                "overwrite": False
            }
        }
    }

    def parse(self, response):
        """Extract product data from listing pages"""

        # Extract all products on current page
        for product in response.css('article.product_pod'):
            yield {
                "title": product.css("h3 a::attr(title)").get(),
                "price": product.css("pprice_color::text").get(),
                "price_numeric": self.extract_price(product.css("p.price_color::text").get()),
                "availability": product.css("p.availability::text").getall()[-1].strip(),
                "rating": product.css("p.star-rating::attr(class)").get().split()[-1],
                "url": response.urljoin(product.css("h3 a::attr(href)").get()),
                "scraped_at": datetime.now().isoformat(),
                "source": "books.toscrape.com"
            }
    
        # Follow pagination
        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, self.parse)
    
    def extract_price(self, price_string):
        """Convert price string to float"""
        if price_string:
            return float(price_string.replace("£","").replace("$","").strip())
        return None
