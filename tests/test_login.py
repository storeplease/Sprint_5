import data
from helpers import ActionHelper, TestHelper
from locators import RegistrationLoginLocators, CardsLocators

class TestUserLogin:
    def test_login(self, driver, create_user):
        email = create_user["email"]
        password = create_user["password"]

        ActionHelper.open_page(driver, data.BASE_URL)
        ActionHelper.get_text(driver, CardsLocators.APPLY_BUTTON)
        ActionHelper.click(driver, RegistrationLoginLocators.REGISTER_BUTTON)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.EMAIL_INPUT, email)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.PASSWORD_INPUT, password)
        ActionHelper.click(driver, RegistrationLoginLocators.LOGIN_SUBMIT_BUTTON)
        assert ActionHelper.get_text(driver, RegistrationLoginLocators.PROFILE_NAME) == data.USER_PROFILE_NAME

    def test_logout(self, driver, create_user):
        email = create_user["email"]
        password = create_user["password"]

        ActionHelper.open_page(driver, data.BASE_URL)
        ActionHelper.click(driver, RegistrationLoginLocators.REGISTER_BUTTON)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.EMAIL_INPUT, email)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.PASSWORD_INPUT, password)
        ActionHelper.click(driver, RegistrationLoginLocators.LOGIN_SUBMIT_BUTTON)
        ActionHelper.click(driver, RegistrationLoginLocators.LOGOUT_BUTTON)
        assert ActionHelper.get_text(driver, RegistrationLoginLocators.REGISTER_BUTTON) == data.REGISTER_BUTTON_TEXT
