import os

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


load_dotenv("test_config.env")
load_dotenv()


@pytest.fixture
def config():
    store_url = os.getenv("STORE_URL", "https://adnabu-store-assignment1.myshopify.com/")
    if not store_url:
        pytest.fail("STORE_URL must be set to the AdNabuTestStore URL.")

    return {
        "store_url": store_url,
        "store_password": os.getenv("STORE_PASSWORD", "AdNabuQA"),
        "product_query": os.getenv("PRODUCT_QUERY", "snowboard"),
        "headless": os.getenv("HEADLESS", "true").lower() == "true",
    }


@pytest.fixture
def driver(config):
    options = Options()
    if config["headless"]:
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1440,900")
    options.add_argument("--disable-gpu")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)

    yield browser

    browser.quit()
