import pytest
from selenium import webdriver

from Ui_Page import AuthPage

@pytest.fixture(scope="module")
def setup_driver():
    _driver =  webdriver.Firefox()
    _driver.implicitly_wait(45)
    _driver.maximize_window()
    yield _driver
    _driver.quit()



def test_tab(setup_driver):
    ui_page = AuthPage(setup_driver)
    ui_page.go()
    ui_page.test_clic()
