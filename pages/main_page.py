from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import time

class MainPage(BasePage):
    QUESTION_LOCATORS = [
        (By.ID, "accordion__heading-0"),
        (By.ID, "accordion__heading-1"),
        (By.ID, "accordion__heading-2"),
        (By.ID, "accordion__heading-3"),
        (By.ID, "accordion__heading-4"),
        (By.ID, "accordion__heading-5"),
        (By.ID, "accordion__heading-6"),
        (By.ID, "accordion__heading-7")
    ]
    
    ANSWER_LOCATORS = [
        (By.ID, "accordion__panel-0"),
        (By.ID, "accordion__panel-1"),
        (By.ID, "accordion__panel-2"),
        (By.ID, "accordion__panel-3"),
        (By.ID, "accordion__panel-4"),
        (By.ID, "accordion__panel-5"),
        (By.ID, "accordion__panel-6"),
        (By.ID, "accordion__panel-7")
    ]
    
    ORDER_BUTTON_TOP = (By.XPATH, "//button[text()='Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[text()='Заказать'])[2]")
    
    SCOOTER_LOGO = (By.XPATH, "//a[@class='Header_LogoScooter__3lsAR']")
    YANDEX_LOGO = (By.XPATH, "//a[@class='Header_LogoYandex__3TSOI']")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.accept_cookies()
    
    def click_question(self, question_index):
        question_element = self.find_element(self.QUESTION_LOCATORS[question_index])
        self.driver.execute_script("arguments[0].scrollIntoView();", question_element)
        
        time.sleep(1)
        
        try:
            self.click_element(self.QUESTION_LOCATORS[question_index])
            print(f"Обычный клик на вопрос {question_index}")
        except Exception as e:
            print(f"Обычный клик не сработал: {e}, пробуем JavaScript клик")
            self.click_element_js(self.QUESTION_LOCATORS[question_index])
        

        time.sleep(2)
    
    def get_answer_text(self, answer_index):
        try:
            answer_element = self.wait_for_element_visible(self.ANSWER_LOCATORS[answer_index])
            
            if answer_element.is_displayed():
                text = answer_element.text
                print(f"Получен текст ответа {answer_index}: '{text}'")
                return text
            else:
                print(f"Ответ {answer_index} найден, но не отображается")
                return ""
        except Exception as e:
            print(f"Не удалось получить текст ответа {answer_index}: {e}")
            return ""
    
    def is_answer_displayed(self, answer_index):
        try:
            element = self.wait_for_element_visible(self.ANSWER_LOCATORS[answer_index])
            is_displayed = element.is_displayed()
            print(f"Ответ {answer_index} отображается: {is_displayed}")
            return is_displayed
        except Exception as e:
            print(f"Ответ {answer_index} не отображается: {e}")
            return False
    
    def click_order_button_top(self):
        print("Клик на верхнюю кнопку 'Заказать'")
        self.click_element(self.ORDER_BUTTON_TOP)
        print("Верхняя кнопка 'Заказать' нажата")
    
    def click_order_button_bottom(self):
        print("Поиск нижней кнопки 'Заказать'")
        
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        
        bottom_button_locators = [
            (By.XPATH, "(//button[text()='Заказать'])[2]"),
            (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button"),
            (By.CLASS_NAME, "Button_Middle__1CSJM"),
        ]
        
        for i, locator in enumerate(bottom_button_locators):
            try:
                print(f"Попытка {i+1}: поиск по локатору {locator}")
                button = self.find_element(locator)
                print(f"Найдена кнопка: {button.text}")
                self.click_element_js(locator)
                print("Нижняя кнопка 'Заказать' нажата")
                return
            except Exception as e:
                print(f"Локатор {locator} не сработал: {e}")
                continue
        
        try:
            print("Поиск всех кнопок 'Заказать' на странице")
            all_order_buttons = self.driver.find_elements(By.XPATH, "//button[text()='Заказать']")
            print(f"Найдено кнопок 'Заказать': {len(all_order_buttons)}")
            
            if len(all_order_buttons) >= 2:
                print("Кликаем на вторую кнопку 'Заказать'")
                self.click_element_js(all_order_buttons[1])
                print("Вторая кнопка 'Заказать' нажата")
            else:
                raise Exception(f"Не найдено достаточно кнопок 'Заказать'. Найдено: {len(all_order_buttons)}")
        except Exception as e:
            print(f"Все попытки найти нижнюю кнопку не удались: {e}")
            self.driver.save_screenshot("debug_bottom_button.png")
            print("Сделан скриншот debug_bottom_button.png")
            raise
    
    def click_scooter_logo(self):
        self.click_element(self.SCOOTER_LOGO)
    
    def click_yandex_logo(self):
        self.click_element(self.YANDEX_LOGO)