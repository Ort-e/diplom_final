import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from config import UI_URL, USER_ID, USER_KEY


class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Авторизация через Local Storage")
    def authenticate(self) -> None:
        self.driver.get("https://ru.yougile.com/")
        self.driver.execute_script(
            f"window.localStorage.setItem('user_id', '{USER_ID}');")
        self.driver.execute_script(
            f"window.localStorage.setItem('user_key', '{USER_KEY}');")
        self.driver.get(UI_URL)

    def find_element_and_click(self, locator: tuple) -> None:
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def find_element_and_send_keys(self, locator: tuple, text: str) -> None:
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)
