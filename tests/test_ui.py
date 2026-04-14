import uuid
import allure
import random
from selenium.webdriver.support.ui import WebDriverWait
from pages_ui.ui_projects_page import UIProjectsPage
from pages_api.projects_page import ProjectsPage
from pages_api.utils import verify_and_clean_via_api
import pytest



@pytest.mark.ui
@allure.story("Создание проектов через UI с различными вариантами названия")
@allure.title("Создание проекта в нижнем регистре")
def test_create_project_lowercase(driver) -> None:
    page = UIProjectsPage(driver)
    page.authenticate()

    project_name = f"test project lower {uuid.uuid4().hex[:6]}"
    page.create_project(project_name)
    verify_and_clean_via_api(driver, project_name)


@pytest.mark.ui
@allure.story("Создание проектов через UI с различными вариантами названия")
@allure.title("Создание проекта в верхнем регистре")
def test_create_project_uppercase(driver) -> None:
    page = UIProjectsPage(driver)
    page.authenticate()

    project_name = f"TEST PROJECT UPPER {uuid.uuid4().hex[:6].upper()}"
    page.create_project(project_name)
    verify_and_clean_via_api(driver, project_name)


@pytest.mark.ui
@allure.story("Создание проектов через UI с различными вариантами названия")
@allure.title("Создание проекта в смешанном регистре")
def test_create_project_mixed_case(driver) -> None:
    page = UIProjectsPage(driver)
    page.authenticate()

    project_name = f"TeSt MiXeD cAsE {uuid.uuid4().hex[:6]}"
    page.create_project(project_name)
    verify_and_clean_via_api(driver, project_name)


@pytest.mark.ui
@allure.story("Создание проектов через UI с различными вариантами названия")
@allure.title("Создание проекта со знаками препинания")
def test_create_project_punctuation(driver) -> None:
    page = UIProjectsPage(driver)
    page.authenticate()

    project_name = f"Test! Project, with: punctuation? {uuid.uuid4().hex[:4]}"
    page.create_project(project_name)
    verify_and_clean_via_api(driver, project_name)


@pytest.mark.ui
@allure.story("Создание проектов через UI с различными вариантами названия")
@allure.title("Создание проекта состоящего только из цифр")
def test_create_project_numbers_only(driver) -> None:
    page = UIProjectsPage(driver)
    page.authenticate()

    project_name = str(random.randint(1000000000, 9999999999))
    page.create_project(project_name)
    verify_and_clean_via_api(driver, project_name)
