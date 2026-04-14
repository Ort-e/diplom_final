import allure
from selenium.webdriver.common.by import By
from pages_ui.base_page import BasePage


class UIProjectsPage(BasePage):
    BTN_PLUS = (
        By.CSS_SELECTOR,
        '.w-16.h-16.relative[aria-expanded="false"]',
        )
    BTN_PROJECT_WITH_TASKS = (
        By.XPATH,
        "//div[contains(text(), 'Проект с задачами')]",
        )
    INPUT_PROJECT_NAME = (
        By.CSS_SELECTOR,
        'input[placeholder="Введите название проекта…"]',
        )
    BTN_ADD_PROJECT = (
        By.CSS_SELECTOR,
        'div.flex.bg-action-default.text-invert.px-16.py-12.plain-text-semibold',
        )

    @allure.step("Создание проекта через UI с именем {name}")
    def create_project(self, name: str) -> None:
        with allure.step("Нажать на плюс"):
            self.find_element_and_click(self.BTN_PLUS)
        with allure.step("Выбрать 'Проект с задачами'"):
            self.find_element_and_click(self.BTN_PROJECT_WITH_TASKS)
        with allure.step("Ввести название проекта"):
            self.find_element_and_send_keys(self.INPUT_PROJECT_NAME, name)
        with allure.step("Нажать 'Добавить'"):
            self.find_element_and_click(self.BTN_ADD_PROJECT)
