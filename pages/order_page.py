from selenium.webdriver.common.by import By
from .base_page import BasePage

class OrderPage(BasePage):
    FIRST_NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_STATION = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_STATION_OPTION = (By.XPATH, "//div[text()='Бульвар Рокоссовского']")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    
    DELIVERY_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    TODAY_DATE = (By.XPATH, "//div[contains(@class, 'day--today')]")
    RENTAL_PERIOD = (By.XPATH, "//div[text()='* Срок аренды']")
    RENTAL_PERIOD_OPTION = (By.XPATH, "//div[text()='сутки']")
    COLOR_BLACK = (By.ID, "black")
    COLOR_GREY = (By.ID, "grey")
    COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")
    
    CONFIRM_BUTTON = (By.XPATH, "//button[text()='Да']")
    SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader')]")
    
    def fill_first_page(self, first_name, last_name, address, phone):
        self.input_text(self.FIRST_NAME, first_name)
        self.input_text(self.LAST_NAME, last_name)
        self.input_text(self.ADDRESS, address)
        self.click_element(self.METRO_STATION)
        self.click_element(self.METRO_STATION_OPTION)
        self.input_text(self.PHONE, phone)
        self.click_element(self.NEXT_BUTTON)
    
    def fill_second_page(self, comment, color='black'):
        self.click_element(self.DELIVERY_DATE)
        self.click_element(self.TODAY_DATE)
        
        self.click_element(self.RENTAL_PERIOD)
        self.click_element(self.RENTAL_PERIOD_OPTION)
        
        if color == 'black':
            self.click_element(self.COLOR_BLACK)
        else:
            self.click_element(self.COLOR_GREY)
            
        self.input_text(self.COMMENT, comment)
        self.click_element(self.ORDER_BUTTON)
    
    def confirm_order(self):
        self.click_element(self.CONFIRM_BUTTON)
    
    def get_success_message(self):
        return self.wait_for_element_visible(self.SUCCESS_MESSAGE).text