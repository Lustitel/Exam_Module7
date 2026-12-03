import allure

from config.ui_urls import UI_BASE_PAGE_URL
from pages.actions import PageAction

class BasePage(PageAction):
    def __init__(self, page):
        super().__init__(page)
        self.home_url = UI_BASE_PAGE_URL
        self.all_movies_link = 'a[href="/movies"]'

    @allure.step("Переход на 'Все фильмы' из шапки")
    def go_to_all_movies(self):
        self.click(self.all_movies_link)