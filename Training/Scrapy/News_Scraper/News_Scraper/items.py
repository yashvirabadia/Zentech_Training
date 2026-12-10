# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

# from dataclasses import dataclass
import scrapy

# @dataclass
class NewsScraperItem(scrapy.Item):
    # define the fields for your item here like:
    # name: str | None = None
    
    title = scrapy.Field() 
    url = scrapy.Field()
    authorName = scrapy.Field()
    publishedDate = scrapy.Field()
    description = scrapy.Field()
    content = scrapy.Field()
    category = scrapy.Field()
    imgUrl = scrapy.Field()
    image_urls = scrapy.Field()
    images = scrapy.Field()
