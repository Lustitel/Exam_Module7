import allure

from config.ui_urls import UI_LOGIN_PAGE_URL
from pages.base_page import BasePage

class CinescopeLoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.url = UI_LOGIN_PAGE_URL

        self.email_input = '[data-qa-id="login_email_input"]'
        self.password_input = '[data-qa-id="login_password_input"]'
        self.submit_button = '[data-qa-id="login_submit_button"]'

    @allure.step("Переход на страницу входа")
    def open(self):
        self.open_url(self.url)

    @allure.step("Логин пользователя")
    def login(self, email: str, password: str):
        self.enter_text(self.email_input, email)
        self.enter_text(self.password_input, password)
        self.click(self.submit_button)