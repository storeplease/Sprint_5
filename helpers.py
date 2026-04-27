import data
import random
from datetime import datetime
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestHelper:
    @staticmethod
    def generate_email():
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"testuser_{timestamp}{data.USER_EMAIL_DOMAIN}"
 
    @staticmethod
    def generate_card():
        number = datetime.now().strftime("%H%M%S")
        name_card = f'Товар №{number}'
        description_card = f'Описание товара №{number}'
        city_card = random.choice(data.CITY_CARD)
        price_card = random.randint(10, 1999)
        
        return {
            'name': name_card,
            'description': description_card,
            'city': city_card,
            'price': price_card
        }

class ActionHelper:
    @staticmethod
    def click(driver, locator, timeout=20):
        WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable(locator)
        ).click()

    @staticmethod
    def click_formatted(driver, locator, value):
        ActionHelper.click(driver, (locator[0], locator[1].format(value)))

    @staticmethod
    def enter_text(driver, locator, text, timeout=5):
        element = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
        element.clear()
        element.send_keys(text)
    
    @staticmethod
    def enter_text_area(driver, locator, text, timeout=10):
        element = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
        driver.execute_script("arguments[0].value = arguments[1];", element, text)

    @staticmethod
    def open_page(driver, url):
        driver.get(url)

    @staticmethod
    def get_text(driver, locator, timeout=10):
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located(locator)
        ).text
    
    @staticmethod
    def get_text_formatted(driver, locator, value):
        return ActionHelper.get_text(driver, (locator[0], locator[1].format(value)))