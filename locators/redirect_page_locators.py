from selenium.webdriver.common.by import By

class RedirectPageLocators:

    SCOOTER_LOGO = (By.XPATH, '//a[contains(@class, "Header_LogoScooter")]')
    YANDEX_LOGO = (By.XPATH, '//a[contains(@class, "Header_LogoYandex")]')
    MAIN_PAGE_HEADER = (By.XPATH, '//div[contains(@class, "Home_Header")]')
    