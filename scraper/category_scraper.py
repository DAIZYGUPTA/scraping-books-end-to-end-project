import time

from bs4 import BeautifulSoup

from urllib.parse import urljoin

from scraper.product_scraper import (
    extract_product_data
)

from config.settings import (
    REQUEST_DELAY
)

from utils.logger import logger


def extract_product_urls(driver):

    soup = BeautifulSoup(
        driver.page_source,
        "lxml"
    )

    books = soup.find_all(

        "article",

        class_="product_pod"
    )

    product_urls = []

    for book in books:

        product_url = urljoin(

            driver.current_url,

            book.h3.a["href"]
        )

        product_urls.append(
            product_url
        )

    return list(set(product_urls))


def scrape_category(

    driver,

    category_name,

    category_url,

    max_pages=5
):

    logger.info(
        f"Scraping category: {category_name}"
    )

    all_books = []

    visited_urls = set()

    driver.get(category_url)

    current_page = 1

    while current_page <= max_pages:

        logger.info(
            f"{category_name} - Page {current_page}"
        )

        product_urls = extract_product_urls(
            driver
        )

        for product_url in product_urls:

            if product_url in visited_urls:
                continue

            visited_urls.add(
                product_url
            )

            data = extract_product_data(

                driver,

                product_url
            )

            if data:
                all_books.append(data)

            time.sleep(
                REQUEST_DELAY
            )

        soup = BeautifulSoup(
            driver.page_source,
            "lxml"
        )

        next_button = soup.select_one(
            "li.next a"
        )

        if next_button:

            next_page = urljoin(

                driver.current_url,

                next_button["href"]
            )

            driver.get(next_page)

            current_page += 1

        else:
            break

    return all_books