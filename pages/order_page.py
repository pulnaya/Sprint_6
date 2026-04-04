import allure
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step('Ожидание появления формы "Для кого самокат"')
    def wait_user_info_form(self):
        self.find_element_with_wait(OrderPageLocators.USER_INFO_FORM)

    @allure.step('Получение заголовка формы "Для кого самокат"')
    def get_user_info_header(self):
        return self.find_element_with_wait(OrderPageLocators.USER_INFO_HEADER)

    @allure.step('Выбор станции метро в форме "Для кого самокат"')
    def select_metro_station(self, station_name):
        self.click_to_element(OrderPageLocators.METRO_STATION)
        self.find_element_with_wait(OrderPageLocators.METRO_STATION_LIST)
        station_button_locator = (
            OrderPageLocators.METRO_STATION_BUTTON[0],
            OrderPageLocators.METRO_STATION_BUTTON[1].format(station_name)
        )
        self.click_to_element(station_button_locator)

    @allure.step('Заполнение формы "Для кого самокат"')
    def fill_user_info_form(self, user_info):
        self.text_input_to_element(OrderPageLocators.FIRST_NAME, user_info['first_name'])
        self.text_input_to_element(OrderPageLocators.LAST_NAME, user_info['last_name'])
        self.text_input_to_element(OrderPageLocators.ADDRESS, user_info['address'])
        self.text_input_to_element(OrderPageLocators.PHONE_NUMBER, user_info['phone_number'])
        self.select_metro_station(user_info['metro_station'])
        self.click_to_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Получение заголовка формы "Про аренду"')
    def get_rent_info_header(self):
        return self.find_element(OrderPageLocators.RENT_INFO_HEADER)

    @allure.step('Выбор периода аренды')
    def select_rent_period(self, rent_period):
        self.click_to_element(OrderPageLocators.RENT_PERIOD)
        self.click_to_element(self.format_locators(OrderPageLocators.RENT_PERIOD_ITEM, rent_period))

    @allure.step('Выбор черного цвета самоката')
    def select_black_color(self):
        self.click_to_element(OrderPageLocators.BLACK_COLOR)

    @allure.step('Выбор серого цвета самоката')
    def select_grey_color(self):
        self.click_to_element(OrderPageLocators.GREY_COLOR)

    @allure.step('Заполнение формы "Про аренду" без выбора цвета')
    def fill_rent_info_form(self, rent_info):
        self.text_input_to_element(OrderPageLocators.START_DATE, rent_info['start_date'])
        self.select_rent_period(rent_info['rent_period'])
        self.text_input_to_element(OrderPageLocators.COMMENT, rent_info['comment'])

    @allure.step('Клик по кнопке "Заказать" на форме "Про аренду"')
    def click_order_finish_button(self):
        self.click_to_element(OrderPageLocators.ORDER_BUTTON)

    @allure.step('Клик по кнопке "Да" в диалоге подтверждения заказа')
    def confirm_rent(self):
        self.click_to_element(OrderPageLocators.RENT_CONFIRMATION_BUTTON)

    @allure.step('Получение заголовка диалога с информацией о заказе')
    def get_order_info_header(self):
        return self.find_element_with_wait(OrderPageLocators.ORDER_DONE_HEADER)
    