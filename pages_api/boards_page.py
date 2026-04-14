import allure
import requests
from requests import Response
from config import API_URL, HEADERS


class BoardsPage:
    def __init__(self) -> None:
        self.url = f"{API_URL}/boards"

    @allure.step(
        "Создание доски через API с именем: {title} для проекта: {project_id}"
        )
    def create(self, title: str, project_id: str) -> Response:
        return requests.post(
            self.url, headers=HEADERS,
            json={"title": title, "projectId": project_id}
            )

    @allure.step("Получение всех досок через API")
    def get_all(self) -> Response:
        return requests.get(self.url, headers=HEADERS)

    @allure.step("Удаление доски через API с ID: {board_id}")
    def delete(self, board_id: str) -> Response:
        return requests.put(
            f"{self.url}/{board_id}", headers=HEADERS, json={"deleted": True}
            )
