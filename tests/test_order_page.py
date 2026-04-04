import allure
from data import MAIN_PAGE_URL, ORDER_FORM_FINISH_HEADER, USER_INFO_1, USER_INFO_2, RENT_INFO_1, RENT_INFO_2

@allure.suite("Создание заказа  аренды самоката")
class TestOrderFlow:

    @allure.title("Оформление заказа через кнопку в футере")
    def test_make_order_from_heade(self, main_page, order_page, color_method_name = 'select_black_color', user_info = USER_INFO_1, rent_info = RENT_INFO_1):
        main_page.go_to_url(MAIN_PAGE_URL)
        main_page.accept_cookies()
        main_page.click_order_by_header_button()
        
        order_page.wait_user_info_form()
        order_page.fill_user_info_form(user_info)
        order_page.fill_rent_info_form(rent_info)
        
        getattr(order_page, color_method_name)()
        order_page.click_order_finish_button()
        order_page.confirm_rent()
        
        assert ORDER_FORM_FINISH_HEADER in order_page.get_order_info_header().text

    @allure.title("Оформление заказа через кнопку на главной странице")
    def test_make_order_from_content(self,main_page, order_page, color_method_name = 'select_grey_color', user_info = USER_INFO_2, rent_info = RENT_INFO_2):
        main_page.go_to_url(MAIN_PAGE_URL)
        main_page.accept_cookies()
        main_page.click_order_by_content_button()
        
        order_page.wait_user_info_form()
        order_page.fill_user_info_form(user_info)
        order_page.fill_rent_info_form(rent_info)
        
        getattr(order_page, color_method_name)()
        order_page.click_order_finish_button()
        order_page.confirm_rent()
        
        assert ORDER_FORM_FINISH_HEADER in order_page.get_order_info_header().text
