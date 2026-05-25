import os
import time
import logging
import requests

import pandas as pd

from bs4 import BeautifulSoup

from urllib.parse import urljoin

from selenium import webdriver

from selenium.webdriver.chrome.service import Service

from selenium.webdriver.common.by import By

from selenium.webdriver.chrome.options import Options

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC

from webdriver_manager.chrome import ChromeDriverManager


# ---------------------------------------------------
# BASE URL
# ---------------------------------------------------

BASE_URL = "https://books.toscrape.com/"


# ---------------------------------------------------
# CREATE FOLDERS
# ---------------------------------------------------

os.makedirs(
    "logs",
    exist_ok=True
)

os.makedirs(
    "screenshots",
    exist_ok=True
)

os.makedirs(
    "exports",
    exist_ok=True
)

os.makedirs(
    "images",
    exist_ok=True
)


# ---------------------------------------------------
# LOGGING CONFIG
# ---------------------------------------------------

logging.basicConfig(

    filename="logs/scraper.log",

    level=logging.INFO,

    format=(
        "%(asctime)s - "
        "%(levelname)s - "
        "%(message)s"
    )
)

logging.info("Scraper started.")


# ---------------------------------------------------
# START DRIVER
# ---------------------------------------------------

def start_driver(headless=False):

    chrome_options = Options()

    if headless:

        chrome_options.add_argument(
            "--headless"
        )

    chrome_options.add_argument(
        "--window-size=1920,1080"
    )

    chrome_options.add_argument(
        "--disable-blink-features=AutomationControlled"
    )

    chrome_options.add_argument(
        "--disable-infobars"
    )

    chrome_options.add_argument(
        "--disable-dev-shm-usage"
    )

    chrome_options.add_argument(
        "--no-sandbox"
    )

    driver = webdriver.Chrome(

        service=Service(
            ChromeDriverManager().install()
        ),

        options=chrome_options
    )

    return driver


# ---------------------------------------------------
# GET CATEGORY MAPPING
# ---------------------------------------------------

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

    logging.info(
        "Category mapping created."
    )

    return category_map


# ---------------------------------------------------
# EXTRACT PRODUCT URLS
# ---------------------------------------------------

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

        product_urls.append(product_url)

    return list(set(product_urls))


# ---------------------------------------------------
# DOWNLOAD IMAGE
# ---------------------------------------------------

def download_image(
    image_url,
    title
):

    try:

        response = requests.get(
            image_url
        )

        safe_title = (
            title
            .replace("/", "_")
            .replace("\\", "_")
        )

        image_path = (
            f"images/{safe_title}.jpg"
        )

        with open(
            image_path,
            "wb"
        ) as file:

            file.write(
                response.content
            )

        return image_path

    except Exception as e:

        logging.error(
            f"Image download failed: {e}"
        )

        return None


# ---------------------------------------------------
# CLEAN PRICE
# ---------------------------------------------------

def clean_price(price):

    return float(
        price.replace("£", "")
    )


# ---------------------------------------------------
# EXTRACT PRODUCT DATA
# ---------------------------------------------------

def extract_product_data(
    driver,
    product_url
):

    try:

        driver.get(product_url)

        wait = WebDriverWait(
            driver,
            10
        )

        wait.until(

            EC.presence_of_element_located(
                (By.TAG_NAME, "body")
            )
        )

        soup = BeautifulSoup(
            driver.page_source,
            "lxml"
        )

        title = soup.select_one(
            ".product_main h1"
        ).text

        price = soup.select_one(
            ".price_color"
        ).text

        rating = soup.select_one(
            "p.star-rating"
        )["class"][1]

        stock = soup.select_one(
            ".instock.availability"
        ).text.strip()

        category = soup.select(
            ".breadcrumb li a"
        )[2].text

        image_url = urljoin(
            product_url,
            soup.find("img")["src"]
        )

        image_path = download_image(
            image_url,
            title
        )

        data = {

            "title": title,

            "category": category,

            "price": clean_price(price),

            "rating": rating,

            "stock": stock,

            "image_url": image_url,

            "local_image_path": image_path,

            "product_url": product_url
        }

        logging.info(
            f"Scraped: {title}"
        )

        return data

    except Exception as e:

        logging.error(
            f"Failed scraping {product_url}"
        )

        logging.error(str(e))

        return None


# ---------------------------------------------------
# SCRAPE CATEGORY
# ---------------------------------------------------

def scrape_category(

    driver,

    category_name,

    category_url,

    max_pages=5
):

    logging.info(
        f"Scraping category: {category_name}"
    )

    all_books = []

    visited_urls = set()

    driver.get(category_url)

    current_page = 1

    while current_page <= max_pages:

        logging.info(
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

            time.sleep(1)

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


# ---------------------------------------------------
# MAIN SCRAPER
# ---------------------------------------------------

def run_scraper(

    selected_categories,

    max_pages=5,

    headless=False
):

    logging.info(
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

            logging.info(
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

    logging.info(
        "Driver closed."
    )

    df = pd.DataFrame(all_data)

    logging.info(
        f"Total books scraped: {len(df)}"
    )

    return df