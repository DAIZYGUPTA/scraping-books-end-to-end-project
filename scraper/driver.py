from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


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