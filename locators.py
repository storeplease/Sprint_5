class RegistrationLoginLocators:
    REGISTER_BUTTON = ("xpath", "//button[text()='Вход и регистрация']")
    NO_ACCOUNT_BUTTON = ("xpath", "//button[text()='Нет аккаунта']")
    LOGIN_SUBMIT_BUTTON = ("xpath", "//button[text()='Войти']")
    LOGOUT_BUTTON = ("xpath", "//button[text()='Выйти']")
    EMAIL_INPUT = ("name", "email")
    PASSWORD_INPUT = ("name", "password")
    PASSWORD_INPUT_CONFIRM = ("name", "submitPassword")
    SUBMIT_BUTTON = ("xpath", "//button[text()='Создать аккаунт']")
    LOGIN_BUTTON = ("xpath", "//button[text()='Уже есть аккаунт']")
    PROFILE_NAME = ("xpath", "//h3[@class='profileText name']")
    REG_ERROR = ("xpath", "//span[contains(@class, 'input_span') and text()='Ошибка']")

class CardsLocators:
    ADD_CARD_BUTTON = ("xpath", "//button[text()='Разместить объявление']")
    AUTH_REQUIRED_HEADER = ("xpath", "//h1[text()='Чтобы разместить объявление, авторизуйтесь']")
    # Card name
    NAME_INPUT = ("name", "name")
    
    # Category dropdown
    CATEGORY_DROPDOWN_BUTTON = ("xpath", "//input[@name='category']/following-sibling::button")
    CATEGORY_OPTION = ("xpath", "//span[text()='{}']")

    # Condition radio buttons
    CONDITION = ("xpath", "//label[text()='{}']")

    # City dropdown
    CITY_DROPDOWN_BUTTON = ("xpath", "//input[@name='city']/following-sibling::button")
    CITY_OPTION = ("xpath", "//span[text()='{}']")

    # Card description
    DESCRIPTION_INPUT = ("xpath", "//textarea[@placeholder='Описание товара']")

    # Price
    PRICE_INPUT = ("name", "price")

    SUBMIT_CARD_BUTTON = ("xpath", "//button[text()='Опубликовать']")
    APPLY_BUTTON = ("xpath", "//button[text()='Применить']")
    UPLOAD_IMAGE_BUTTON = ("xpath", "//button[contains(@class, 'circleSmall')]")
    CARD_TITLE = ("xpath", "//h2[@class='h2' and text()='{}']")