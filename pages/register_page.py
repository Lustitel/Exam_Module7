import allure

from config.ui_urls import UI_REGISTER_PAGE_URL
from pages.base_page import BasePage

class CinescopeRegisterPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.url = UI_REGISTER_PAGE_URL

        self.full_name_input = '[data-qa-id="register_full_name_input"]'
        self.email_input = '[data-qa-id="register_email_input"]'
        self.password_input = '[data-qa-id="register_password_input"]'
        self.repeat_password_input = '[data-qa-id="register_password_repeat_input"]'
        self.submit_button = '[data-qa-id="register_submit_button"]'

    @allure.step("Переход на страницу регистрации")
    def open(self):
        self.open_url(self.url)

    @allure.step("Регистрация пользователя")
    def register(self, full_name: str, email: str, password: str):
        self.enter_text(self.full_name_input, full_name)
        self.enter_text(self.email_input, email)
        self.enter_text(self.password_input, password)
        self.enter_text(self.repeat_password_input, password)
        self.click(self.submit_button)

    @allure.step("Проверка совпадения email")
    def assert_email_field_is_filled(self, expected_email: str):
        assert self.page.input_value(self.email_input) == expected_email
