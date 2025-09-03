import time
import pytest
from selenium import webdriver

from Api_Page import ApiPage

@pytest.fixture(scope="module")
def setup_driver():
    _driver =  webdriver.Firefox()
    _driver.implicitly_wait(45)
    _driver.maximize_window()
    yield _driver
    _driver.quit()

def test_api(setup_driver):
    api_page = ApiPage(setup_driver)
    api_page.go_api()
    api_page.test_send_keys()
    api_page.test_negativ()

