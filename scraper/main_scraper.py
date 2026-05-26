import pandas as pd

from bs4 import BeautifulSoup

from urllib.parse import urljoin

from scraper.driver import (
    start_driver
)

from scraper.category_scraper import (
    scrape_category
)

from config.constants import (
    BASE_URL
)

from utils.logger import logger


def get_category_mapping(driver):

    driver.get(BASE_URL)

    soup = BeautifulSoup(
        driver.page_source,
        "lxml"
    )

    category_elements = soup.select(
        ".nav-list ul li a"
    )

    category_map = {}

    for category in category_elements:

        category_name = (
            category.text.strip()
        )

        category_url = urljoin(

            BASE_URL,

            category["href"]
        )

        category_map[
            category_name
        ] = category_url

    logger.info(
        "Category mapping created."
    )

    return category_map


def run_scraper(

    selected_categories,

    max_pages=5,

    headless=False
):

    logger.info(
        "Main scraper started."
    )

    driver = start_driver(
        headless=headless
    )

    category_map = get_category_mapping(
        driver
    )

    all_data = []

    for category in selected_categories:

        if category in category_map:

            logger.info(
                f"Starting category: {category}"
            )

            category_url = category_map[
                category
            ]

            books = scrape_category(

                driver,

                category,

                category_url,

                max_pages
            )

            all_data.extend(books)

    driver.quit()

    logger.info(
        "Driver closed."
    )

    df = pd.DataFrame(all_data)

    logger.info(
        f"Total books scraped: {len(df)}"
    )

    return df