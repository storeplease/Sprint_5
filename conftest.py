import pytest
import data
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from helpers import ActionHelper, TestHelper
from locators import RegistrationLoginLocators

@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--headless")
    
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def create_user(driver):
    email = TestHelper.generate_email()
    password = data.USER_PASS
    
    ActionHelper.open_page(driver, data.BASE_URL)
    ActionHelper.click(driver, RegistrationLoginLocators.REGISTER_BUTTON)
    ActionHelper.click(driver, RegistrationLoginLocators.NO_ACCOUNT_BUTTON)
    ActionHelper.enter_text(driver, RegistrationLoginLocators.EMAIL_INPUT, email)
    ActionHelper.enter_text(driver, RegistrationLoginLocators.PASSWORD_INPUT, password)
    ActionHelper.enter_text(driver, RegistrationLoginLocators.PASSWORD_INPUT_CONFIRM, password)
    ActionHelper.click(driver, RegistrationLoginLocators.SUBMIT_BUTTON)
    ActionHelper.get_text(driver, RegistrationLoginLocators.PROFILE_NAME)
    ActionHelper.click(driver, RegistrationLoginLocators.LOGOUT_BUTTON)
    import time
    time.sleep(5)
    ActionHelper.open_page(driver, data.BASE_URL)
    yield {"email": email, "password": password}