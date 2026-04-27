import pytest
import data
from helpers import ActionHelper, TestHelper
from locators import RegistrationLoginLocators, CardsLocators

class TestCards:
    def test_add_card_unauthorized(self, driver):
        ActionHelper.open_page(driver, data.BASE_URL)
        ActionHelper.get_text(driver, CardsLocators.APPLY_BUTTON)
        ActionHelper.click(driver, CardsLocators.ADD_CARD_BUTTON)
        assert ActionHelper.get_text(driver, CardsLocators.AUTH_REQUIRED_HEADER) == data.AUTH_REQUIRED_HEADER_TEXT

    @pytest.mark.parametrize("type", data.TYPE_CARD)
    @pytest.mark.parametrize("condition", data.CONDITION_CARD)
    def test_add_card(self, driver, create_user, condition, type):
        email = create_user["email"]
        password = create_user["password"]

        ActionHelper.open_page(driver, data.BASE_URL)
        ActionHelper.get_text(driver, CardsLocators.APPLY_BUTTON)
        ActionHelper.click(driver, RegistrationLoginLocators.REGISTER_BUTTON)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.EMAIL_INPUT, email)
        ActionHelper.enter_text(driver, RegistrationLoginLocators.PASSWORD_INPUT, password)
        ActionHelper.click(driver, RegistrationLoginLocators.LOGIN_SUBMIT_BUTTON)
        ActionHelper.get_text(driver, RegistrationLoginLocators.PROFILE_NAME)
        ActionHelper.click(driver, CardsLocators.ADD_CARD_BUTTON)

        # Generate card data
        card = TestHelper.generate_card()

        # Fill form using dictionary keys
        ActionHelper.enter_text(driver, CardsLocators.NAME_INPUT, card['name'])
        ActionHelper.enter_text_area(driver, CardsLocators.DESCRIPTION_INPUT, card['description'])
        ActionHelper.enter_text(driver, CardsLocators.PRICE_INPUT, card['price'])

        # Select condition (radio button)
        ActionHelper.click_formatted(driver, CardsLocators.CONDITION, condition)

        # Select category
        ActionHelper.click(driver, CardsLocators.CATEGORY_DROPDOWN_BUTTON)
        ActionHelper.click_formatted(driver, CardsLocators.CATEGORY_OPTION, type)

        # Select city
        ActionHelper.click(driver, CardsLocators.CITY_DROPDOWN_BUTTON)
        ActionHelper.click_formatted(driver, CardsLocators.CITY_OPTION, card['city'])

        ActionHelper.click(driver, CardsLocators.SUBMIT_CARD_BUTTON)
        ActionHelper.get_text(driver, CardsLocators.APPLY_BUTTON)
        ActionHelper.click(driver, CardsLocators.UPLOAD_IMAGE_BUTTON)

        assert ActionHelper.get_text_formatted(driver, CardsLocators.CARD_TITLE, card['name']) == card['name']
