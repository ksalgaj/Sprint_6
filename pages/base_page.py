from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By 
import allure


class BasePage:

    yandex_logo = [By.CLASS_NAME, "Header_LogoYandex__3TSOI"]
    scooter_logo = [By.CLASS_NAME, "Header_LogoScooter__3lsAR"]
    order_button_header = [By.XPATH, "//div[@class='Header_Nav__AGCXC']/button[text()='Заказать']"]

    def __init__(self, driver: WebDriver):
        self.driver = driver

    @allure.step("Кликаем на логотип Яндекс")
    def click_yandex_logo(self):
        self.driver.find_element(*self.yandex_logo).click()

    @allure.step("Кликаем на логотип Самокат")
    def click_scooter_logo(self):
        self.driver.find_element(*self.scooter_logo).click()
    
    @allure.step("Кликаем на кнопку 'Заказать' в хедере")
    def click_order_button_header(self):
        self.driver.find_element(*self.order_button_header).click()

    @allure.step("Переходим через редирект на dzen.ru")
    def switch_to_new_tab(self):
        current_window = self.driver.current_window_handle 
        WebDriverWait(self.driver, 5).until(expected_conditions.number_of_windows_to_be(2)) 

        for window in self.driver.window_handles:
            if window != current_window: 
                new_window = window
                break

        self.driver.switch_to.window(new_window) 
        WebDriverWait(self.driver, 20).until(expected_conditions.url_contains("dzen.ru"))
