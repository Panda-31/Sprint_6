from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
    
    def click_element_js(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        self.driver.execute_script("arguments[0].click();", element)
    
    def input_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def wait_for_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def accept_cookies(self):
        cookie_banner_locator = (By.CLASS_NAME, "App_CookieConsent__1yUIN")
        cookie_button_locator = (By.XPATH, "//button[contains(text(), 'да все привыкли')]")
        
        try:
            if self.wait_for_element_visible(cookie_banner_locator):
                print("Найден куки-баннер, закрываем...")
                self.click_element(cookie_button_locator)
                print("Куки-баннер закрыт")
        except TimeoutException:
            print("Куки-баннер не найден, продолжаем...")
            pass