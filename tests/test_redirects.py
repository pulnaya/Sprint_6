import allure
from data import ORDER_PAGE_URL, SCOOTER_HEADER, DZEN_DOMAIN

@allure.suite('Тесты переходов по ссылкам в верхнем меню')
class TestTransitionPage:

    @allure.title('Переход на главную страницу по логотипу "Самокат"')
    def test_transition_by_scooter_logo(self, redirect_page):

        redirect_page.go_to_url(ORDER_PAGE_URL)
        redirect_page.go_to_main_page_by_scooter_logo()

        assert SCOOTER_HEADER in redirect_page.get_main_header_text()

    @allure.title('Переход на страницу Дзена по логотипу "Яндекс"')
    def test_transition_by_yandex_logo(self, redirect_page):

        redirect_page.go_to_url(ORDER_PAGE_URL)
        redirect_page.go_to_dzen_by_yandex_logo()

        assert redirect_page.wait_dzen_page(DZEN_DOMAIN)