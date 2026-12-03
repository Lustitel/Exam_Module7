import allure
import pytest
from playwright.sync_api import expect

@allure.epic("Тестирование UI")
@allure.feature("Регистрация")
@pytest.mark.ui
class TestRegistration:

    @allure.title("Успешная регистрация нового пользователя")
    def test_registration(self, register_page, page, test_user):
        email = test_user.email
        full_name = test_user.fullName
        password = test_user.password

        register_page.register(full_name, email, password)

        expect(page.get_by_text("Подтвердите свою почту")).to_be_visible()