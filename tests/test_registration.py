import data
from helpers import ActionHelper, TestHelper
from locators import RegistrationLoginLocators

class TestUserRegistration:
    def test_registration_new(self, driver):
        unique_email = TestHelper.generate_email()
        ActionHelper.open_page(driver, data.BASE_URL)
        ActionHelper.get_text(driver, RegistrationLoginLocators.REGISTER_BUTTON)
        ActionHelper.click(driver, RegistrationLoginLocators.REGISTER_BUTTON)
        ActionHelper.click(driver, RegistrationLoginLocators.NO_ACCOUNT_BUTTON)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.EMAIL_INPUT, unique_email)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.PASSWORD_INPUT, data.USER_PASS)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.PASSWORD_INPUT_CONFIRM, data.USER_PASS)
        ActionHelper.click(driver, RegistrationLoginLocators.SUBMIT_BUTTON)
        assert ActionHelper.get_text(driver, RegistrationLoginLocators.PROFILE_NAME) == data.USER_PROFILE_NAME

    def test_mask_email(self, driver):
        ActionHelper.open_page(driver, data.BASE_URL)
        ActionHelper.get_text(driver, RegistrationLoginLocators.REGISTER_BUTTON)
        ActionHelper.click(driver, RegistrationLoginLocators.REGISTER_BUTTON)
        ActionHelper.click(driver, RegistrationLoginLocators.NO_ACCOUNT_BUTTON)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.EMAIL_INPUT, data.USER_EMAIL_ERROR)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.PASSWORD_INPUT, data.USER_PASS)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.PASSWORD_INPUT_CONFIRM, data.USER_PASS)
        ActionHelper.click(driver, RegistrationLoginLocators.SUBMIT_BUTTON)
        assert data.ERROR_MESSAGE in ActionHelper.get_text(driver, RegistrationLoginLocators.REG_ERROR)

    def test_existed_user(self, driver, create_user):
        email = create_user["email"]
        password = create_user["password"]
        ActionHelper.open_page(driver, data.BASE_URL)
        ActionHelper.get_text(driver, RegistrationLoginLocators.REGISTER_BUTTON)
        ActionHelper.click(driver, RegistrationLoginLocators.REGISTER_BUTTON)
        ActionHelper.click(driver, RegistrationLoginLocators.NO_ACCOUNT_BUTTON)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.EMAIL_INPUT, email)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.PASSWORD_INPUT, password)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.PASSWORD_INPUT_CONFIRM, password)
        ActionHelper.click(driver, RegistrationLoginLocators.SUBMIT_BUTTON)
        assert data.ERROR_MESSAGE in ActionHelper.get_text(driver, RegistrationLoginLocators.REG_ERROR)

    