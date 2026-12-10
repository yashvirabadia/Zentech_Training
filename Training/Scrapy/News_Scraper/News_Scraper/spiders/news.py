import scrapy
import News_Scraper.items as NewsScraperItem

class NewsSpider(scrapy.Spider):
    name = "news"
    allowed_domains = ["www.thehindu.com", "th-i.thgim.com"]
    start_urls = ["https://www.thehindu.com/news/international/"]

    custom_settings = {
        "DEPTH_PRIORITY": 1,
        "SCHEDULER_DISK_QUEUE": "scrapy.squeues.PickleFifoDiskQueue",
        "SCHEDULER_MEMORY_QUEUE": "scrapy.squeues.FifoMemoryQueue",
        "ITEM_PIPELINES": {'scrapy.pipelines.images.ImagesPipeline': 1},
        "IMAGES_STORE": "downloaded_images",
    }
    
    def parse(self, response):

        page = response.meta.get("page", 1)
        # data = response.xpath("/html/body/section[6]/div")
        links =  response.css("div.right-content h3.title.big a::attr(href)").getall()

        for link in links:
            yield response.follow(link, callback=self.parse_article)

        next_page = response.css('a.page-link.next::attr(href)').get()

        if next_page and page < 5:
            next_page = response.urljoin(next_page)

            yield response.follow(
                next_page,
                callback=self.parse,
                meta={"page": page + 1}
            )

    def parse_article(self, response):

        category_data = response.xpath('//p[@class="updated-time"]/span/text()').getall()
        news_category = category_data[-1] if category_data else None

        item = NewsScraperItem.NewsScraperItem()

        
        
        item["title"] = response.css("h1::text").get()
        item["url"] = response.url
        item["authorName"] = response.css("div.author-name a::text").get()
        item["publishedDate"] = response.xpath('//p[@class="updated-time"]/span/text()').get()
        item["description"] = response.css("h2.sub-title::text").get()
        item["content"] = "\n".join(response.css("#schemaDiv p::text").getall()).strip()
        item["category"] = news_category
        # item["imgUrl"] = response.css('img::attr(src)').get() or response.css('source::attr(srcset)').get()
        # item["image_urls"] = [response.urljoin(item["imgUrl"])] if item["imgUrl"] else []

        image_candidates = response.css(
            'source::attr(srcset), '
            'img::attr(src), '
            'img::attr(data-src), '
            'img::attr(data-original)'
        ).getall()

        img_url = None

        for candidate in image_candidates:
            # srcset can contain multiple URLs with different resolutions
            candidate_url = candidate.split(",")[-1].strip().split()[0]

            if "th-i.thgim.com" in candidate_url:
                img_url = candidate_url
                break

        item["imgUrl"] = response.urljoin(img_url) if img_url else None

        item["image_urls"] = [item["imgUrl"]] if item["imgUrl"] else []

        self.logger.info(f"IMAGE URL: {item['imgUrl']}")
        self.logger.info(f"IMAGE URLS: {item['image_urls']}")

        yield item
