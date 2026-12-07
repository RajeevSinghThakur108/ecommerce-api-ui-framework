import json
from pathlib import Path
from dotenv import load_dotenv


# load_dotenv()

BASE_DIR = Path(__file__).parent.parent
def load_json(file_name: str) -> dict:
    file_path = BASE_DIR / "test_data" / file_name
    with open(file_path , "r") as file:
        return json.load(file)
    
    

def load_env(env_path: str = ".env"):
    return load_dotenv(BASE_DIR / env_path) 