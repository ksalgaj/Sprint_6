import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By 
import allure


class TrackPage():

    track_view_button = [By.XPATH, "//button[text()='Посмотреть']"]

    def __init__(self, driver: WebDriver):
        self.driver = driver

    @allure.step("Ожидаем появление страницы отслеживания статуса заказа")
    def wait_is_track_page_opened(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(self.track_view_button))

    
