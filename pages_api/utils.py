import allure
from selenium.webdriver.support.ui import WebDriverWait
from pages_api.projects_page import ProjectsPage


def verify_and_clean_via_api(driver, project_name: str) -> None:
    api = ProjectsPage()

    with allure.step(f"Проверка создания проекта '{project_name}' через API"):
        def check_project_exists(d):
            response = api.get_all().json()
            all_projects = response.get("content", [])
            return next(
                (p for p in all_projects if p["title"] == project_name), None
            )

        target_project = WebDriverWait(driver, 10, poll_frequency=0.5).until(
            check_project_exists,
            message=f"Проект {project_name} не найден через API после 10 секунд ожидания"
        )

    with allure.step("Очистка тестовых данных (удаление проекта)"):
        api.delete(target_project["id"])