import pytest
import allure
from data import MAIN_PAGE_URL, ANSWERS_DATA


@allure.suite("Тесты раздела 'Вопросы о важном'")
class TestMainPage:
    
    @pytest.mark.parametrize('num', [0, 1, 2, 3, 4, 5, 6, 7])
    @allure.title("Проверка ответа на вопрос №{num}")
    def test_question_and_answers(self, num, main_page):
        main_page.go_to_url(MAIN_PAGE_URL)
        main_page.accept_cookies()
        assert main_page.get_question_answer(num) == ANSWERS_DATA[num]
        