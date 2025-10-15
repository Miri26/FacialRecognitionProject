import requests
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup


internal_urls = set()

def is_url_valid(url: str):
    parsed = urlparse(url)
    return bool(parsed.netloc) and bool(parsed.scheme)

def get_all_website_links(url: str, max_urls: int):
    urls = set()

    domain_name = urlparse(url).netloc
    soup = BeautifulSoup(requests.get(url).content, 'html.parser')

    for a_tag in soup.findAll('a'):
        href = a_tag.attrs.get('href')
        if href == "" or href is None:
            continue

        href = urljoin(url, href)
        parsed_href = urlparse(href)

        href = parsed_href.scheme + "://" + parsed_href.netloc + parsed_href.path
        if not is_url_valid(href) or domain_name not in href:
            continue

        urls.add(href)
        internal_urls.add(href)
        if len(internal_urls) == max_urls:
            return None
    return urls

total_urls_visited = 0

def find_all_urls(url: str, max_urls: int | None = 30):
    global total_urls_visited
    total_urls_visited += 1

    links = get_all_website_links(url, max_urls)

    if links:
        for link in links:
            if total_urls_visited > max_urls:
                break
            find_all_urls(link, max_urls=max_urls)
    return list(internal_urls)
