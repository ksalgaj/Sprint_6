from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By 
import allure
from constants.urls import Urls


class BasePage:

    yandex_logo = [By.CLASS_NAME, "Header_LogoYandex__3TSOI"]
    scooter_logo = [By.CLASS_NAME, "Header_LogoScooter__3lsAR"]

    def __init__(self, driver: WebDriver):
        self.driver = driver

    @allure.step("Открываем главную страницу")
    def open_main_page(self):
        self.driver.get(Urls.MAIN_PAGE)
    
    def find_element(self, locator):
        return WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(locator)
        )
    
    def find_elements(self, locator):
        return WebDriverWait(self.driver, 5).until(
        expected_conditions.presence_of_all_elements_located(locator)
    )

    def click_button(self, locator):
        element = WebDriverWait(self.driver, 5).until(
            expected_conditions.element_to_be_clickable(locator)
        )
        element.click()

    def get_text(self, locator):
        return self.find_element(locator).text
    
    def send_keys_to_element(self, locator, text):
        element = self.find_element(locator)
        element.send_keys(text)   

    def is_url_contains(self, text: str) -> bool:
        return text in self.driver.current_url     

    def scroll_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    @allure.step("Кликаем на логотип Яндекс")
    def click_yandex_logo(self):
        self.click_button(self.yandex_logo)

    @allure.step("Кликаем на логотип Самокат")
    def click_scooter_logo(self):
        self.click_button(self.scooter_logo)

    @allure.step("Переходим через редирект на dzen.ru")
    def switch_to_new_tab(self):
        current_window = self.driver.current_window_handle 
        WebDriverWait(self.driver, 5).until(expected_conditions.number_of_windows_to_be(2)) 

        for window in self.driver.window_handles:
            if window != current_window: 
                new_window = window
                break

        self.driver.switch_to.window(new_window) 
        WebDriverWait(self.driver, 20).until(expected_conditions.url_contains(Urls.DZEN_PAGE))

    @allure.step("Проверяем, что открыта главная страница Самоката")
    def is_main_page_opened(self):
        return self.is_url_contains(Urls.MAIN_PAGE)

    @allure.step("Проверяем, что произошёл редирект на dzen.ru")
    def is_dzen_page_opened(self):
        return self.is_url_contains(Urls.DZEN_PAGE)
   
