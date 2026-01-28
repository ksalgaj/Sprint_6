from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By 
from selenium.common.exceptions import ElementClickInterceptedException
import allure

class MainPage:

    faq_question = [
        (By.ID, "accordion__heading-0"),
        (By.ID, "accordion__heading-1"),
        (By.ID, "accordion__heading-2"),
        (By.ID, "accordion__heading-3"),
        (By.ID, "accordion__heading-4"),
        (By.ID, "accordion__heading-5"),
        (By.ID, "accordion__heading-6"),
        (By.ID, "accordion__heading-7"),
    ]

    faq_answer = [
        (By.ID, "accordion__panel-0"),
        (By.ID, "accordion__panel-1"),
        (By.ID, "accordion__panel-2"),
        (By.ID, "accordion__panel-3"),
        (By.ID, "accordion__panel-4"),
        (By.ID, "accordion__panel-5"),
        (By.ID, "accordion__panel-6"),
        (By.ID, "accordion__panel-7")
    ]

    order_button_main = [By.XPATH, "//button[contains(@class, 'Button_Middle')]"]

    def __init__(self, driver: WebDriver):
        self.driver = driver

    @allure.step(f"Кликаем по вопросу FAQ")
    def click_faq_question(self, index):
        element = WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.faq_question[index]))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)        

        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step(f"Получаем текст ответа на вопрос FAQ")
    def get_faq_answer_text(self, index):
        return WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(self.faq_answer[index])).text
    
    @allure.step("Кликаем по кнопке 'Заказать' на главной странице")
    def click_order_button_main(self):
        order_button_el = WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(self.order_button_main))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", order_button_el)
        order_button_el.click()
        