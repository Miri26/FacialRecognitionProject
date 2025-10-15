import requests
import scrapy
import numpy as np
import cv2
from scrapy import Spider

from ..items import ImageItem
from deepface import DeepFace


class ImageSpider(Spider):
    name = "image_spider"

    def __init__(self, *args, **kwargs):
        super(ImageSpider, self).__init__(*args, **kwargs)
        self.start_urls: str = kwargs.get('start_url')

    async def start(self):
        yield scrapy.Request(url=self.start_urls, callback=self.parse)

    def parse(self, response):
        img_urls = response.css('img::attr(src)').getall()
        absolute_urls = [response.urljoin(url) for url in img_urls]
        valid_urls = self._filter_images_without_faces(absolute_urls)

        item = ImageItem()
        item['image_urls'] = valid_urls
        item['page_url'] = response.url
        yield item

    @staticmethod
    def _filter_images_without_faces(image_urls: list[str]) -> list[str]:
        images_with_faces = []

        for image_url in image_urls:
            response = requests.get(image_url)
            image_array = np.frombuffer(response.content, np.uint8)
            image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

            try:
                DeepFace.extract_faces(img_path=image)
            except ValueError as _:
                pass
            else:
                images_with_faces.append(image_url)

        return images_with_faces
