from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from locators.main_page_locators import MainPageLocators

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10
        self.wait = WebDriverWait(self.driver, self.timeout)
    
    def go_to_url(self, url):
        self.driver.get(url)
    
    def find_element_with_wait(self, locator):
        self.wait.until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)
    
    def click_to_element(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.find_element(*locator).click()
    
    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text
    
    def scroll_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
    
    def format_locators(self, locator, num):
        method, locator_template = locator
        formatted_locator = locator_template.format(num)
        return method, formatted_locator

    def wait_for_url_contains(self, value):
        return self.wait.until(EC.url_contains(value))

    def change_browser_tab(self, tab_number):
        self.driver.switch_to.window(self.driver.window_handles[tab_number])

    def text_input_to_element(self, locator, text):
        element = self.find_element_with_wait(locator)
        element.clear()
        element.send_keys(text)

    def accept_cookies(self):
        """Закрытие баннера с куки"""
        try:
            cookie_button = self.wait.until(
                EC.element_to_be_clickable(MainPageLocators.COOKIE_BANNER)
            )
            cookie_button.click()
            print("Cookie banner closed")
        except:
            print("No cookie banner found")
