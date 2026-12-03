import allure
import pytest
from playwright.sync_api import expect

@allure.epic("Тестирование UI")
@allure.feature("Вход")
@pytest.mark.ui
class TestLogin:

    @allure.title("Успешный логин зарегистрированного пользователя")
    def test_login(self, login_page, page, registered_user):
        email = registered_user.email
        password = registered_user.password

        login_page.login(email, password)

        expect(page.get_by_text("Вы вошли в аккаунт")).to_be_visible()
        expect(page).to_have_url(login_page.home_url)
