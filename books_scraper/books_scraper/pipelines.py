# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
from books_app.models import Book

class BooksScraperPipeline:
    def process_item(self, item, spider):
        return item

class DjangoWriterPipeline:
    def process_item(self, item, spider):
        Book.objects.create(
            title=item['title'],
            price=item['price'],
            rating=item['rating'],
            detail_url=item['detail_url']
        )
        return item
