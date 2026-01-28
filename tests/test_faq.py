import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


import pytest
import allure
from selenium.webdriver.remote.webdriver import WebDriver
from pages.main_page import MainPage


class TestFAQ:

    @allure.title("Проверка всех вопросов FAQ в разделе Вопросы о важном")
    @allure.description("Проверяем, что каждый вопрос FAQ раскрывает правильный текст ответа на главной странице")
    @pytest.mark.parametrize(
             "index, expected_text",
             [
                (0, "Сутки — 400 рублей. Оплата курьеру — наличными или картой."),
                (1, "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."),
                (2, "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."),
                (3, "Только начиная с завтрашнего дня. Но скоро станем расторопнее."),
                (4, "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."),
                (5, "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."),
                (6, "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."),
                (7, "Да, обязательно. Всем самокатов! И Москве, и Московской области.")
             ],
             ids=[f"Вопрос {i+1}" for i in range(8)]
    )
    def test_faq(self, driver: WebDriver, index, expected_text):
        
        with allure.step(f"Открываем главную страницу"):
            driver.get("https://qa-scooter.praktikum-services.ru")

        main_page = MainPage(driver)

        main_page.click_faq_question(index)

        answer_text = main_page.get_faq_answer_text(index)

        assert expected_text in answer_text, f"Текст ответа не соответствует для вопроса {index+1}" 
