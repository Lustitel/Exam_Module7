import re
import allure
import pytest
from playwright.sync_api import expect
from utils.data_generator import DataGenerator


def _assert_review_card(review_page, author: str, text: str, rating: int):
    review_card = review_page.get_review_card(author, text)
    expect(review_card).to_be_visible()
    expect(review_card.locator("h3")).to_have_text(
        re.compile(rf"Ре(?:й|и\u0306)тинг:\s*{rating}/5")
    )
    return review_card


@allure.epic("Тестирование UI")
@allure.feature("Отзывы")
@pytest.mark.ui
class TestReviews:

    @allure.story("Создание отзыва")
    @allure.title("Успешная отправка отзыва на фильм")
    @pytest.mark.positive
    @pytest.mark.smoke
    def test_review_success(self, review_page, page, test_review, registered_user):
        with allure.step("Заполнить и отправить форму отзыва"):
            review_page.review_movie(test_review.text, test_review.rating)

        with allure.step("Проверить уведомление и отображение карточки отзыва"):
            expect(page.get_by_text("Отзыв успешно создан")).to_be_visible()
            _assert_review_card(review_page, registered_user.fullName, test_review.text, test_review.rating)

        with allure.step("Проверить сохранение отзыва после перезагрузки страницы"):
            page.reload()
            _assert_review_card(review_page, registered_user.fullName, test_review.text, test_review.rating)

    @allure.story("Редактирование отзыва")
    @allure.title("Успешное редактирование отзыва на фильм")
    @pytest.mark.positive
    @pytest.mark.regression
    def test_edit_review(self, review_page, page, test_review, registered_user):
        with allure.step("Создать исходный отзыв"):
            review_page.review_movie(test_review.text, test_review.rating)
            old_card = _assert_review_card(review_page, registered_user.fullName, test_review.text, test_review.rating)

        with allure.step("Отредактировать текст и оценку отзыва"):
            new_text = f"Updated {DataGenerator.generate_review()}"
            new_rating = 1 if test_review.rating != 1 else 2
            review_page.edit_review(registered_user.fullName, test_review.text, new_text, new_rating)

        with allure.step("Проверить уведомление и обновление карточки отзыва"):
            expect(page.get_by_text("Отзыв успешно обновлен")).to_be_visible()
            _assert_review_card(review_page, registered_user.fullName, new_text, new_rating)
            expect(old_card).to_be_hidden()

        with allure.step("Проверить сохранение обновлённого отзыва после перезагрузки страницы"):
            page.reload()
            _assert_review_card(review_page, registered_user.fullName, new_text, new_rating)
            expect(old_card).to_be_hidden()

    @allure.story("Удаление отзыва")
    @allure.title("Успешное удаление отзыва на фильм")
    @pytest.mark.positive
    @pytest.mark.regression
    def test_delete_review(self, review_page, page, test_review, registered_user):
        with allure.step("Создать отзыв для последующего удаления"):
            review_page.review_movie(test_review.text, test_review.rating)
            review_card = _assert_review_card(review_page, registered_user.fullName, test_review.text, test_review.rating)

        with allure.step("Удалить отзыв через меню действий"):
            review_page.delete_review(registered_user.fullName, test_review.text)

        with allure.step("Проверить уведомление об удалении и исчезновение карточки"):
            expect(page.get_by_text("Отзыв успешно удален")).to_be_visible()
            expect(review_card).to_be_hidden()

        with allure.step("Проверить отсутствие отзыва после перезагрузки страницы"):
            page.reload()
            expect(page.get_by_text("Отзывов нет. Оставьте отзыв первым!")).to_be_visible()
            expect(review_card).to_be_hidden()
