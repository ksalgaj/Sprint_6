import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By 
import allure
from locators.locators_orden_page import OrderPageLocators as Locators


class OrderPage:

    def __init__(self, driver: WebDriver):
        self.driver = driver
    
    @allure.step("Ожидаем появления поля 'Имя'")
    def wait_name(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(Locators.name_input))

    @allure.step("Вводим имя")
    def set_name(self, name):
        self.driver.find_element(*Locators.name_input).send_keys(name)

    @allure.title("Вводим фамилию")
    def set_surname(self, surname):
        self.driver.find_element(*Locators.surname_input).send_keys(surname)

    @allure.step("Вводим адрес")
    def set_address(self, address):
        self.driver.find_element(*Locators.address_input).send_keys(address)

    @allure.step("Кликаем на поле метро")
    def click_metro_input(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(Locators.metro_input)).click()

    @allure.step("Выбираем станцию метро")
    def choose_metro(self, station_name):
        self.click_metro_input()
        locator_option = [By.XPATH, Locators.option.format(station_name=station_name)]
        option_metro = WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(locator_option))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", option_metro)
        option_metro.click()

    @allure.step("Вводим номер телефона")
    def set_number(self, number):
        self.driver.find_element(*Locators.phone_number_input).send_keys(number)

    @allure.step("Кликаем на кнопку 'Далее'")
    def click_next_button(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(Locators.next_button))
        self.driver.find_element(*Locators.next_button).click()

    def click_next_month_button(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(Locators.next_month_button))
        self.driver.find_element(*Locators.next_month_button).click()

    @allure.step("Выбираем дату доставки")
    def set_delivery_time(self, date):
        self.driver.find_element(*Locators.delivery_time_input).click()
        self.click_next_month_button()
        day_locator  = [By.XPATH, Locators.day_delivery.format(day=date)]
        self.driver.find_element(*day_locator).click()

    @allure.step("Открываем выпадающий список 'Срок аренды'")
    def click_rental_period(self):
        dropdown_control = WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(Locators.rental_period))
        dropdown_control.click()

    @allure.step("Выбираем срок аренды")
    def select_rental_period(self, rental_period):
        self.click_rental_period()

        WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(Locators.option_time))

        options = self.driver.find_elements(*Locators.option_time)

        for option in options:
            if option.text == rental_period :   # нужен ли клик в календаре на следующий месяц?
                option.click()
                break

    @allure.step("Выбираем цвет самоката")
    def select_color(self, color):
        if color == 'чёрный жемчуг':
            self.driver.find_element(*Locators.checkbox_black).click()
        elif color == 'серая безысходность':
            self.driver.find_element(*Locators.checkbox_gray).click()
        elif color == '':
            pass

    @allure.step("Вводим комментарий курьеру")
    def set_courier_comment(self, comment):
        self.driver.find_element(*Locators.courier_comment_input).send_keys(comment)

    @allure.step("Кликаем на кнопку 'Да'")
    def click_yes_button(self):
        self.driver.find_element(*Locators.yes_button).click()

    @allure.step("Кликаем на кнопку 'Заказать'")
    def click_order_midle_button(self):
        self.driver.find_element(*Locators.order_midle_button).click()

    @allure.step("Проверяем появление окна успешного заказа")
    def check_success_order_modal(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(Locators.order_success_modal))
        WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(Locators.order_success_text))
        return True
    
    @allure.step("Кликаем на кнопку 'Статус заказа'")
    def click_order_status_button(self):
        self.driver.find_element(*Locators.order_status_button).click()
