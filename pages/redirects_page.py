import allure
from locators.redirect_page_locators import RedirectPageLocators 
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class RedirectPage(BasePage):

    @allure.step('Переходим на главную страницу через логотип "Самокат"')
    def go_to_main_page_by_scooter_logo(self):
        self.click_to_element(RedirectPageLocators.SCOOTER_LOGO)

    @allure.step('Получение текста заголовка на главной странице')
    def get_main_header_text(self):
        return ' '.join(self.find_element_with_wait(RedirectPageLocators.MAIN_PAGE_HEADER).text.split())

    @allure.step('Переход на Дзен через логотип "Яндекс"')
    def go_to_dzen_by_yandex_logo(self):
        current_tabs = len(self.driver.window_handles)
        self.click_to_element(RedirectPageLocators.YANDEX_LOGO)
        self.wait.until(lambda driver: len(driver.window_handles) > current_tabs)
        self.change_browser_tab(-1)

    @allure.step('Ожидание загрузки страницы Дзена')
    def wait_dzen_page(self, domain):
        return self.wait_for_url_contains(domain)
    
    def click_to_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
    
    def change_browser_tab(self, tab_index):
        self.driver.switch_to.window(self.driver.window_handles[tab_index])
