from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class AuthPage:

    def __init__(self, _driver):
        self.driver = _driver


    def go(self):
        self.driver.get("https://fstravel.com/")

    def test_clic(self):

        WebDriverWait(self.driver, 20).until(
             EC.presence_of_element_located((By.CSS_SELECTOR, '[class="v-icon-user-14"]'))).click()


        WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'div[class="v-modal-close v-icon-close-1"]'))).click()


        WebDriverWait(self.driver, 20).until(
                 EC.element_to_be_clickable((By.CSS_SELECTOR, '[id="v-favorite"]'))).click()



        WebDriverWait(self.driver, 20).until(
             EC.visibility_of_element_located((By.CSS_SELECTOR,"[href='/avia']"))).click()

        WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "span[class='v-icon-store v-basket-icon']"))).click()

        element = WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "body[id='top']")))
        element.find_element(By.CSS_SELECTOR,'[title="Закрыть"]').click()




       # self.driver.find_element(By.XPATH, '[data-f1-close="Закрыть"]').click()