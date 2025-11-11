import scrapy
from books_scraper.items import BookItem

class BooksSpider(scrapy.Spider):
    name = "books"
    start_urls = ['https://books.toscrape.com/']

    def parse(self, response):
        for card in response.css('article.product_pod'):
            item = BookItem()
            item['title'] = card.css('h3 a::attr(title)').get()
            item['price'] = card.css('p.price_color::text').get()
            item['rating'] = card.css('p.star-rating::attr(class)').re_first(r'star-rating\s+(\w+)')
            item['detail_url'] = response.urljoin(card.css('h3 a::attr(href)').get())
            yield item

        next_page = response.css('li.next a::attr(href)').get()
        if next_page:
            yield response.follow(next_page, self.parse)

