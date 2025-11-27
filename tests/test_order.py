import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from pages.main_page import MainPage
from pages.order_page import OrderPage

class TestOrder:
    ORDER_DATA = [
        (
            "Иван",
            "Петров", 
            "ул. Ленина, д. 10",
            "+79991234567",
            "Оставить у двери",
            'black',
            "top"
        ),
        (
            "Мария",
            "Сидорова",
            "пр. Мира, д. 25", 
            "+79997654321",
            "Позвонить за 10 минут",
            'grey',
            "bottom"
        )
    ]
    
    @allure.title("Полный процесс заказа самоката - {entry_point} точка входа")
    @pytest.mark.parametrize("first_name,last_name,address,phone,comment,color,entry_point", ORDER_DATA)
    def test_complete_order_flow(self, driver, first_name, last_name, address, phone, comment, color, entry_point):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        with allure.step(f"Нажать кнопку 'Заказать' ({entry_point} точка входа)"):
            print(f"Начало теста заказа для {first_name} {last_name} ({entry_point} вход)")
            if entry_point == "top":
                main_page.click_order_button_top()
            else:
                main_page.click_order_button_bottom()
        
        with allure.step("Заполнить первую страницу заказа"):
            print(f"Заполнение данных: {first_name} {last_name}, {address}, {phone}")
            order_page.fill_first_page(first_name, last_name, address, phone)
        
        with allure.step("Заполнить вторую страницу заказа"):
            print(f"Заполнение доп. данных: {comment}, цвет: {color}")
            order_page.fill_second_page(comment, color)
        
        with allure.step("Подтвердить заказ"):
            order_page.confirm_order()
        
        with allure.step("Проверить сообщение об успешном создании заказа"):
            success_message = order_page.get_success_message()
            assert "Заказ оформлен" in success_message, f"Ожидалось сообщение об успешном заказе, но получено: {success_message}"
            print(f"Заказ успешно оформлен: {success_message}")
    
    @allure.title("Проверка перехода на главную страницу через логотип Самоката")
    def test_scooter_logo_redirect(self, driver):
        main_page = MainPage(driver)
        
        with allure.step("Кликнуть на логотип Самоката"):
            main_page.click_scooter_logo()
        
        with allure.step("Проверить, что находимся на главной странице"):
            current_url = driver.current_url
            assert "qa-scooter" in current_url, f"Ожидался переход на главную страницу Самоката, но текущий URL: {current_url}"
    
    @allure.title("Проверка перехода на Дзен через логотип Яндекса")
    def test_yandex_logo_redirect(self, driver):
        main_page = MainPage(driver)
        
        with allure.step("Запомнить текущее окно"):
            original_window = driver.current_window_handle
        
        with allure.step("Кликнуть на логотип Яндекса"):
            main_page.click_yandex_logo()
        
        with allure.step("Переключиться на новое окно"):
            WebDriverWait(driver, 10).until(lambda d: len(d.window_handles) > 1)
            new_window = [window for window in driver.window_handles if window != original_window][0]
            driver.switch_to.window(new_window)
        
        with allure.step("Проверить, что открылась страница Дзена"):
            WebDriverWait(driver, 10).until(lambda d: "dzen.ru" in d.current_url)
            current_url = driver.current_url
            assert "dzen.ru" in current_url, f"Ожидался переход на Дзен, но текущий URL: {current_url}"