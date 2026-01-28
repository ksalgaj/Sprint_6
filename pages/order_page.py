import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from selenium.webdriver.common.by import By 
import allure
from locators.locators_orden_page import OrderPageLocators as Locators
from pages.base_page import BasePage 


class OrderPage(BasePage):

    @allure.step("Вводим имя")
    def set_name(self, name):
        self.send_keys_to_element(Locators.name_input, name)

    @allure.title("Вводим фамилию")
    def set_surname(self, surname):
        self.send_keys_to_element(Locators.surname_input, surname)

    @allure.step("Вводим адрес")
    def set_address(self, address):
        self.send_keys_to_element(Locators.address_input, address)

    @allure.step("Кликаем на поле метро")
    def click_metro_input(self):
        self.click_button(Locators.metro_input)

    @allure.step("Выбираем станцию метро")
    def choose_metro(self, station_name):
        self.click_button(Locators.metro_input)
        locator_option = [By.XPATH, Locators.option.format(station_name=station_name)]
        self.scroll_element(locator_option)
        self.click_button(locator_option)

    @allure.step("Вводим номер телефона")
    def set_number(self, number):
        self.send_keys_to_element(Locators.phone_number_input, number)

    @allure.step("Кликаем на кнопку 'Далее'")
    def click_next_button(self):
        self.click_button(Locators.next_button)

    @allure.step("Выбираем дату доставки")
    def set_delivery_time(self, date):
        self.click_button(Locators.delivery_time_input)
        self.click_button(Locators.next_month_button)
        day_locator  = [By.XPATH, Locators.day_delivery.format(day=date)]
        self.click_button(day_locator)

    @allure.step("Выбираем срок аренды")
    def select_rental_period(self, rental_period):
        self.click_button(Locators.rental_period)

        options = self.find_elements(Locators.option_time)

        for option in options:
            if option.text == rental_period :
                option.click()
                break

    @allure.step("Выбираем цвет самоката")
    def select_color(self, color):
        if color == 'чёрный жемчуг':
            self.click_button(Locators.checkbox_black)
        elif color == 'серая безысходность':
            self.click_button(Locators.checkbox_gray)
        elif color == '':
            pass

    @allure.step("Вводим комментарий курьеру")
    def set_courier_comment(self, comment):
        self.send_keys_to_element(Locators.courier_comment_input, comment)

    @allure.step("Кликаем на кнопку 'Да'")
    def click_yes_button(self):
        self.click_button(Locators.yes_button)

    @allure.step("Кликаем на кнопку 'Заказать'")
    def click_order_midle_button(self):
        self.click_button(Locators.order_midle_button)

    @allure.step("Проверяем появление окна успешного заказа")
    def check_success_order_modal(self):
        self.find_element(Locators.order_success_modal)
        self.find_element(Locators.order_success_text)
        return True
    
    @allure.step("Кликаем на кнопку 'Статус заказа'")
    def click_order_status_button(self):
        self.click_button(Locators.order_status_button)

    @allure.step("Ожидаем появление страницы отслеживания статуса заказа")
    def wait_is_track_page_opened(self):
        self.find_element(Locators.track_view_button)
