import allure
import requests
from requests import Response
from config import API_URL, HEADERS


class ProjectsPage:
    def __init__(self) -> None:
        self.url = f"{API_URL}/projects"

    @allure.step("Создание проекта через API с именем: {title}")
    def create(self, title: str) -> Response:
        return requests.post(self.url, headers=HEADERS, json={"title": title})

    @allure.step("Получение всех проектов через API")
    def get_all(self) -> Response:
        return requests.get(self.url, headers=HEADERS)

    @allure.step("Удаление проекта через API с ID: {project_id}")
    def delete(self, project_id: str) -> Response:
        return requests.put(
            f"{self.url}/{project_id}", headers=HEADERS, json={
                "deleted": True
                }
                )
