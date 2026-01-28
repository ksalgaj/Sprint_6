from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By 
from selenium.common.exceptions import ElementClickInterceptedException
import allure
from pages.base_page import BasePage 

class MainPage(BasePage):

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

    order_button_header = [By.XPATH, "//div[@class='Header_Nav__AGCXC']/button[text()='Заказать']"]
    order_button_main = [By.XPATH, "//button[contains(@class, 'Button_Middle')]"]

    @allure.step("Кликаем по вопросу FAQ")
    def click_faq_question(self, index):
        self.scroll_element(self.faq_question[index])

        try:
            self.click_button(self.faq_question[index]) 
        except ElementClickInterceptedException:
            element = self.find_element(self.faq_question[index])
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получаем текст ответа на вопрос FAQ")
    def get_faq_answer_text(self, index):
        return self.get_text(self.faq_answer[index])
    
    @allure.step("Кликаем по кнопке 'Заказать' на главной странице")
    def click_order_button_main(self):
        self.scroll_element(self.order_button_main)
        self.click_button(self.order_button_main)

    @allure.step("Кликаем на кнопку 'Заказать' в хедере")
    def click_order_button_header(self):
        self.click_button(self.order_button_header)

    def click_order_button(self, order_button):
        if order_button == "order_button_header":
            self.click_order_button_header()
        elif order_button == "order_button_main":
            self.click_order_button_main()
