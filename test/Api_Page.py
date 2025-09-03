import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class ApiPage:

    def __init__(self, _driver):
        self.Keys = None
        self.driver = _driver


    def go_api(self):
        self.driver.get("https://fstravel.com/")

    def test_send_keys(self):

       name = WebDriverWait(self.driver, 20).until(
             EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[class="input js-name"]')))
       name.send_keys("Elina")
       time.sleep(3)

       phone = WebDriverWait(self.driver, 20).until(
           EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[class="input js-phone"]')))
       phone.send_keys("891830000000")
       time.sleep(3)

       email = WebDriverWait(self.driver, 20).until(
           EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[class="input js-phone"]')))
       email.send_keys("elina.77@mail.ru")
       time.sleep(3)

       WebDriverWait(self.driver, 20).until(
           EC.presence_of_element_located((By.CSS_SELECTOR, '[class="button form_submit"]'))).click()

#Негативные проверки
    def test_negativ(self):
        name = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[class="input js-name"]')))
        name.send_keys("00000")
        time.sleep(3)

        phone = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[class="input js-phone"]')))
        phone.send_keys("Elina")
        time.sleep(3)

        email = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, 'input[class="input js-phone"]')))
        email.send_keys("     ")
        time.sleep(3)

        WebDriverWait(self.driver, 20).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '[class="button form_submit"]'))).click()


