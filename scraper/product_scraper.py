from bs4 import BeautifulSoup

from urllib.parse import urljoin
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from scraper.image_downloader import (
    download_image
)

from scraper.data_cleaner import (
    clean_price
)

from utils.logger import logger
from utils.retry_handler import retry_operation
from utils.validators import (
    is_valid_price,
    is_non_empty
)

def extract_product_data(
    driver,
    product_url
):

    try:

        retry_operation(
              lambda: driver.get(product_url)
         )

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

        if not is_non_empty(title):
            return None
        
        if not is_valid_price(
            clean_price(price)
            ):
            return None
        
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

        logger.info(
            f"Scraped: {title}"
        )

        return data

    except Exception as e:

        logger.error(
            f"Error scraping {product_url}"
        )

        logger.error(str(e))

        return None