from selenium.webdriver.common.by import By

class MainPageLocators:

    QUESTION_LOCATOR = (By.ID, "accordion__heading-{}")
    ANSWER_LOCATOR = (By.ID, "accordion__panel-{}")
    FAQ_SECTION = (By.CLASS_NAME, "Home_FourPart__1uthg")

    HEADER_ORDER_BUTTON = (By.XPATH, '//div[contains(@class, "Header_Nav")]/button[text()="Заказать"]')
    SECTION_ORDER_BUTTON = (By.XPATH, '//div[contains(@class, "Home_FinishButton")]/button[text()="Заказать"]')

    COOKIE_BANNER = (By.ID, "rcc-confirm-button")