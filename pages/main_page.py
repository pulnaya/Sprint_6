from selenium.webdriver.common.by import By
from .base_page import BasePage
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC
import allure


class MainPage(BasePage):
    
    @allure.step('Клик на вопрос')
    def click_to_question(self, question_index):
        locator = self.format_locators(MainPageLocators.QUESTION_LOCATOR, question_index)
        self.scroll_to_element(MainPageLocators.FAQ_SECTION)
        question_element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", question_element)
        self.click_to_element(locator)
    
    @allure.step('Получение текста ответа')
    def get_answer_text(self, question_index):
        locator = self.format_locators(MainPageLocators.ANSWER_LOCATOR, question_index)
        return self.get_text_from_element(locator)
    
    @allure.step('Получение ответа на вопрос')
    def get_question_answer(self, question_index):
        self.click_to_question(question_index)
        answer_text = self.get_answer_text(question_index)
        return answer_text
    
    @allure.step('Открытие формы заказа самоката по кнопке в футере')
    def click_order_by_header_button(self):
        self.click_to_element(MainPageLocators.HEADER_ORDER_BUTTON)

    @allure.step('Открытие формы заказа по кнопке в секции "Как это работает"')
    def click_order_by_content_button(self):
        self.scroll_to_element(MainPageLocators.SECTION_ORDER_BUTTON)
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.SECTION_ORDER_BUTTON))
        self.click_to_element(MainPageLocators.SECTION_ORDER_BUTTON)
