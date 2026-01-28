import pytest
import allure
from selenium import webdriver

@pytest.fixture
def driver():
    with allure.step('Открываем браузер Firefox'):
        driver = webdriver.Firefox()

    yield driver 

    with allure.step('Закрываем браузер Firefox'):
        driver.quit()