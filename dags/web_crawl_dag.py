import os
import subprocess
from datetime import datetime

from airflow.sdk import task
# from scrapy.crawler import CrawlerProcess, CrawlerRunner
# from scrapy.utils.project import get_project_settings
# from scrapy.utils.reactor import install_reactor

from dag_utils.consts import WEBSITE_TO_CRAWL, FORMATTED_IMAGES_PATH
from dag_utils.crawler_utils.route_finder import find_all_urls
from web_crawlers.settings import IMAGES_STORE
# from dag_utils.web_crawlers.spiders.image_spider import ImageSpider
from airflow import DAG


with DAG(
        dag_id="web_crawl_dag",
        catchup=False,
        start_date=datetime(2025, 1, 1),
) as dag:
    @task
    def crawl_website_for_urls(url: str, max_urls: int | None = None):
        if not os.path.exists(IMAGES_STORE):
            os.makedirs(IMAGES_STORE)

        if not os.path.exists(FORMATTED_IMAGES_PATH):
            os.makedirs(FORMATTED_IMAGES_PATH)

        return find_all_urls(url, max_urls)

    @task(max_active_tis_per_dag=1)
    def crawl_page_for_images(url: str):
        # crawler_process = CrawlerProcess(get_project_settings())
        # crawler_process.crawl(ImageSpider, start_url=url)
        # crawler_process.start()
        result = subprocess.run(
            ["scrapy", "crawl", "image_spider", "-a", f"start_url={url}"],
            cwd="/opt/airflow/dags",
        )

    urls = crawl_website_for_urls(WEBSITE_TO_CRAWL, 5)
    crawl_page_for_images.expand(url=urls)
