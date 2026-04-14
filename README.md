# YouGile UI/API Test Automation Project

Проект автоматизированного тестирования для сервиса управления задачами YouGile.
Включает в себя проверку создания сущностей как через REST API, так и через UI с использованием Selenium WebDriver.

* Ссылка на финальный проект: [https://orte.yonote.ru/share/3f218038-29f2-436a-90c3-b3dc22418dc7](https://orte.yonote.ru/share/3f218038-29f2-436a-90c3-b3dc22418dc7)

## Структура проекта
* `config.py` / `.env` - Настройки окружения и чувствительные данные
* `pages_api/` - Классы для взаимодействия с API
* `pages_ui/` - Классы паттерна Page Object для UI
* `tests/` - Набор тестов (API и UI)

## Предварительные требования
1. Установленный Python 3.9+
2. Установленный Allure CLI (для просмотра отчетов)
3. Google Chrome и совместимый ChromeDriver

## Установка

1. Клонируйте репозиторий.
2. Создайте виртуальное окружение: `python -m venv venv`
3. Активируйте виртуальное окружение:
   * Windows: `venv\Scripts\activate`
   * macOS/Linux: `source venv/bin/activate`
4. Установите зависимости: `pip install -r requirements.txt`
5. Переименуйте/создайте файл `.env` в корне проекта и заполните его по шаблону:
 API_URL=https://ru.yougile.com/api-v2
UI_URL=https://ru.yougile.com/team
API_TOKEN=UXNfvH4aq6cf69HwPBuYnnoPLnquRUwW5YwgdySZJOYlbW3BprR2WlGZlEV22KWM
USER_ID=06656240-fbbf-4a3d-97e5-371eea0be6e2
USER_KEY=1776179131935_0967406dccb788af19f4942bfb8346e13e3ad8eb3bcdfa6e473c7a325fc2fdc6

## Запуск тестов

**Все тесты с формированием Allure-отчета:**
```bash
pytest --alluredir=allure-results


**Только API тесты:**
```bash
pytest -m api --alluredir=allure-results

**Только UI тесты:**
pytest -m ui --alluredir=allure-results