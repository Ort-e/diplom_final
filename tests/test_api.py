import uuid
import allure
from pages_api.projects_page import ProjectsPage
from pages_api.boards_page import BoardsPage
from pages_api.columns_page import ColumnsPage
import pytest


@pytest.mark.api
@allure.story("CRUD операции для проектов через API")
@allure.title("Успешное создание, чтение и удаление проекта")
def test_project_crud() -> None:
    page = ProjectsPage()
    project_name = f"Test Project {uuid.uuid4().hex[:8]}"

    with allure.step("Создание проекта"):
        create = page.create(project_name)
        assert create.status_code == 201
        project_id = create.json().get("id")

    with allure.step("Проверка наличия проекта в списке"):
        get_all = page.get_all()
        ids = [p["id"] for p in get_all.json()["content"]]
        assert project_id in ids

    with allure.step("Удаление проекта"):
        delete = page.delete(project_id)
        assert delete.status_code == 200

    with allure.step("Проверка отсутствия проекта после удаления"):
        ids_after = [p["id"] for p in page.get_all().json()["content"]]
        assert project_id not in ids_after


@pytest.mark.api
@allure.story("CRUD операции для досок через API")
@allure.title("Успешное создание, чтение и удаление досок")
def test_board_crud() -> None:
    projects = ProjectsPage()
    boards = BoardsPage()

    project = projects.create(f"Temp Project {uuid.uuid4().hex[:6]}")
    project_id = project.json().get("id")

    board1 = boards.create(f"Board 1 {uuid.uuid4().hex[:6]}", project_id)
    board1_id = board1.json().get("id")

    board2 = boards.create(f"Board 2 {uuid.uuid4().hex[:6]}", project_id)
    board2_id = board2.json().get("id")

    ids = [b["id"] for b in boards.get_all().json()["content"]]
    assert board1_id in ids

    delete = boards.delete(board1_id)
    assert delete.status_code == 200

    ids_after = [b["id"] for b in boards.get_all().json()["content"]]
    assert board1_id not in ids_after

    boards.delete(board2_id)
    projects.delete(project_id)


@pytest.mark.api
@allure.story("CRUD операции для колонок через API")
@allure.title("Успешное создание, чтение и удаление колонок")
def test_column_crud() -> None:
    projects = ProjectsPage()
    boards = BoardsPage()
    columns = ColumnsPage()

    project = projects.create(f"Temp Project {uuid.uuid4().hex[:6]}")
    project_id = project.json().get("id")

    board = boards.create(f"Temp Board {uuid.uuid4().hex[:6]}", project_id)
    board_id = board.json().get("id")

    create = columns.create(f"Test Column {uuid.uuid4().hex[:6]}", board_id)
    assert create.status_code == 201
    column_id = create.json().get("id")

    ids = [c["id"] for c in columns.get_all().json()["content"]]
    assert column_id in ids

    delete = columns.delete(column_id)
    assert delete.status_code == 200

    ids_after = [c["id"] for c in columns.get_all().json()["content"]]
    assert column_id not in ids_after

    boards.delete(board_id)
    projects.delete(project_id)


@pytest.mark.api
@allure.story("Проверка создания сущностей с пробелом в названии")
@allure.title("Создание проекта с пробелом")
def test_create_project_with_space() -> None:
    projects = ProjectsPage()
    project_name = f"Проект {uuid.uuid4().hex[:4]} с пробелом"

    response = projects.create(project_name)
    assert response.status_code == 201
    project_id = response.json().get("id")

    projects.delete(project_id)


@pytest.mark.api
@allure.story("Проверка создания сущностей с пробелом в названии")
@allure.title("Создание доски с пробелом")
def test_create_board_with_space() -> None:
    projects = ProjectsPage()
    boards = BoardsPage()

    project = projects.create(f"Proj {uuid.uuid4().hex[:4]}")
    project_id = project.json().get("id")

    board_name = f"Доска {uuid.uuid4().hex[:4]} с пробелом"
    response = boards.create(board_name, project_id)
    assert response.status_code == 201
    board_id = response.json().get("id")

    boards.delete(board_id)
    projects.delete(project_id)


@pytest.mark.api
@allure.story("Проверка создания сущностей с пробелом в названии")
@allure.title("Создание колонки с пробелом")
def test_create_column_with_space() -> None:
    projects = ProjectsPage()
    boards = BoardsPage()
    columns = ColumnsPage()

    project = projects.create(f"Proj {uuid.uuid4().hex[:4]}")
    project_id = project.json().get("id")
    board = boards.create(f"Board {uuid.uuid4().hex[:4]}", project_id)
    board_id = board.json().get("id")

    column_name = f"Колонка {uuid.uuid4().hex[:4]} с пробелом"
    response = columns.create(column_name, board_id)
    assert response.status_code == 201
    column_id = response.json().get("id")

    columns.delete(column_id)
    boards.delete(board_id)
    projects.delete(project_id)
