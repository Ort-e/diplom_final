import allure
import requests
from requests import Response
from config import API_URL, HEADERS


class ColumnsPage:
    def __init__(self) -> None:
        self.url = f"{API_URL}/columns"

    @allure.step(
        "Создание колонки через API с именем: {title} для доски: {board_id}"
        )
    def create(self, title: str, board_id: str) -> Response:
        return requests.post(
            self.url, headers=HEADERS, json={
                "title": title, "boardId": board_id
                }
        )

    @allure.step("Получение всех колонок через API")
    def get_all(self) -> Response:
        return requests.get(self.url, headers=HEADERS)

    @allure.step("Удаление колонки через API с ID: {column_id}")
    def delete(self, column_id: str) -> Response:
        return requests.put(
            f"{self.url}/{column_id}", headers=HEADERS, json={"deleted": True}
            )
