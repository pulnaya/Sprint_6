import pytest
from selenium import webdriver
from pages.main_page import MainPage
from pages.redirects_page import RedirectPage
from pages.order_page import OrderPage

@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    return page

@pytest.fixture
def redirect_page(driver):
    page = RedirectPage(driver)
    return page

@pytest.fixture
def order_page(driver):
    page = OrderPage(driver)
    return page