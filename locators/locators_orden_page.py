from selenium.webdriver.common.by import By

class OrderPageLocators:

    name_input = [By.XPATH, "//input[contains(@placeholder, '* Имя')]"] 
    surname_input = [By.XPATH, "//input[contains(@placeholder, '* Фамилия')]"]
    address_input = [By.XPATH, "//input[contains(@placeholder, '* Адрес: куда привезти заказ')]"] 

    metro_input = [By.XPATH, "//div[@class='select-search']//input"]
    option = ("//button[contains(@class,'select-search__option') and .//div[text()='{station_name}']]") # шаблон для станции
    
    phone_number_input = [By.XPATH, "//input[contains(@placeholder, '* Телефон: на него позвонит курьер')]"]
    
    next_button = [By.XPATH, "//button[text()='Далее']"]

    delivery_time_input = [By.XPATH, "//input[contains(@placeholder, '* Когда привезти самокат')]"]
    day_delivery = ("//div[contains(@class, 'react-datepicker__day') and not(contains(@class,'outside-month')) and text()='{day}']") # шаблон для дня
    next_month_button = [By.XPATH, "//button[contains(text(), 'Next Month')]"]

    rental_period = [By.CSS_SELECTOR, ".Dropdown-control"]
    option_time = [By.CSS_SELECTOR, ".Dropdown-option"]

    checkbox_black = [By.XPATH, "//input[@id='black']"]
    checkbox_gray = [By.XPATH, "//input[@id='grey']"]

    courier_comment_input = [By.XPATH, "//input[contains(@placeholder, 'Комментарий для курьера')]"]

    order_midle_button = [By.XPATH, "//button[contains(@class, 'Button_Middle') and contains(text(), 'Заказать')]"]

    yes_button = [By.XPATH, "//button[text()='Да']"]
    
    order_success_modal = [By.CSS_SELECTOR, ".Order_Modal__YZ-d3"]

    order_success_text = [By.XPATH, "//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Заказ оформлен')]"]

    order_status_button = [By.XPATH, "//button[text()='Посмотреть статус']"]

    track_view_button = [By.XPATH, "//button[text()='Посмотреть']"]
    