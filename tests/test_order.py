import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


import pytest
import allure
from selenium.webdriver.remote.webdriver import WebDriver
from pages.main_page import MainPage
from pages.order_page import OrderPage 

class TestOrder:

    test_orders = [
        # Набор 1: только обязательные поля
        {
            "name": "Иван",
            "surname": "Петров",
            "address": "г. Москва",
            "station_name": "Преображенская площадь",
            "number": "89022222222",
            "date": 15,
            "rental_period": "двое суток",
            "color": "",
            "comment": ""
        },
        # Набор 2: все поля
        {
            "name": "Мария",
            "surname": "Иванова",
            "address": "Екатеринбург",
            "station_name": "Технопарк",
            "number": "+9033333333",
            "date": 22,
            "rental_period": "сутки",
            "color": "серая безысходность",
            "comment": "Позвонить перед доставкой"
        }
    ] 


    @allure.title("Заказ самоката")
    @allure.description("Проверка успешного заказа самоката с разными данными (только обязательные поля и все поля) и переходом на страницы qa-scooter.praktikum-services.ru и dzen.ru.")
    @pytest.mark.parametrize("order_data, order_button", [
        (test_orders[0], "order_button_header"),
        (test_orders[1], "order_button_main")
    ])
    def test_order(self, driver: WebDriver, order_data, order_button):

        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_order_button(order_button)

        order_page = OrderPage(driver)
        order_page.set_name(order_data["name"])
        order_page.set_surname(order_data["surname"])
        order_page.set_address(order_data["address"])
        order_page.choose_metro(order_data["station_name"])
        order_page.set_number(order_data["number"])

        order_page.click_next_button()

        order_page.set_delivery_time(order_data["date"])
        order_page.select_rental_period(order_data["rental_period"])
        order_page.select_color(order_data["color"])
        order_page.set_courier_comment(order_data["comment"])

        order_page.click_order_midle_button()
        order_page.click_yes_button()

        assert order_page.check_success_order_modal()

        order_page.click_order_status_button()
        order_page.wait_is_track_page_opened()

        main_page.click_scooter_logo()

        assert main_page.is_main_page_opened()

        main_page.click_yandex_logo()
        main_page.switch_to_new_tab()

        assert main_page.is_dzen_page_opened()
