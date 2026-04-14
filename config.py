import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL", "https://ru.yougile.com/api-v2")
UI_URL = os.getenv("UI_URL", "https://ru.yougile.com/team")
API_TOKEN = os.getenv(
    "API_TOKEN",
    ""
    )
USER_ID = os.getenv(
    "USER_ID", 
    "",
    )
USER_KEY = os.getenv(
    "USER_KEY",
    "",
)

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}
