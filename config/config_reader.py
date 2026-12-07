import os
from dotenv import load_dotenv


load_dotenv()

class ConfigReader:
  
    @staticmethod
    def get_base_ui_url() -> str:
        return os.getenv("BASE_UI_URL", "https://automationexercise.com")

    @staticmethod
    def get_base_api_url() -> str:
        return os.getenv("BASE_API_URL", "https://automationexercise.com/api")

    @staticmethod
    def get_credentials() -> dict:
        credentials  = {
            "email": os.getenv("USER_EMAIL" , ""),
            "password": os.getenv("USER_PASSWORD","")
        }
        return credentials

    @staticmethod
    def is_headless() -> bool:
        return os.getenv("HEADLESS", "true").strip().lower() == "true"