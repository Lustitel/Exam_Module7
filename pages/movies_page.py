import allure

from playwright.sync_api import Locator, expect
from config.ui_urls import UI_MOVIE_PAGE_URL
from pages.base_page import BasePage

class CinescopeMoviesPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.url = UI_MOVIE_PAGE_URL

        self.review_input = '[data-qa-id="movie_review_input"]'
        self.send_button = '[data-qa-id="movie_review_submit_button"]'
        self.review_actions_button = '[data-qa-id="movie_review_actions_button"]'
        self.edit_review_button = '[data-qa-id="movie_review_action_edit_button"]'
        self.delete_review_button = '[data-qa-id="movie_review_action_delete_button"]'

    @allure.step("Переход на страницу всех фильмов")
    def open(self):
        self.open_url(self.url)

    @allure.step("Переход на страницу конкретного фильма")
    def open_movie(self, movie_id):
        self.open_url(f"{self.url}/{movie_id}")

    @allure.step("Выбор оценки {rating} для отзыва")
    def select_rating(self, rating: str):
        self.page.get_by_role("combobox").click()
        self.page.get_by_role("option", name=rating, exact=True).click()

    @allure.step("Создание отзыва")
    def review_movie(self, review_text: str, movie_rating: int):
        self.enter_text(self.review_input, review_text)
        self.select_rating(f"{movie_rating}")
        self.click(self.send_button)

    @allure.step("Поиск карточки пользователя")
    def get_review_card(self, author: str, review_text: str) -> Locator:
        return (
            self.page.locator("div.bg-card")
            .filter(has=self.page.get_by_role("heading", name=author, exact=True))
            .filter(has_text=review_text)
        )

    @allure.step("Открыть меню действий для отзыва")
    def open_review_actions(self, author: str, review_text: str):
        card = self.get_review_card(author, review_text)
        card.locator(self.review_actions_button).click()

    @allure.step("Удаление отзыва")
    def delete_review(self, author: str, review_text: str):
        self.open_review_actions(author, review_text)
        self.click(self.delete_review_button)

    @allure.step("Обновление отзыва")
    def edit_review(self, author: str, review_text: str, new_text: str, new_rating: int):
        self.open_review_actions(author, review_text)
        self.click(self.edit_review_button)
        self.review_movie(new_text, new_rating)

