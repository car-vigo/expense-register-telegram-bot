from pathlib import Path
import json
BASE_DIR = Path(__file__).parent.parent.parent

CREDENTIALS_GOOGLE_PATH = BASE_DIR / "config" / "google_credentials.json"
CONFIG_PATH = BASE_DIR / "config" / "config.json"

class Config:
    def __init__(self):
        with open(CONFIG_PATH, "r") as f:
            self.config = json.load(f)

    def get_telegram_token(self):
        return self.config["telegram_token"]

    def get_spreadsheet_id(self):
        return self.config["spreadsheet_id"]
    
    def get_expense_worksheet_id(self):
        return self.config["expense_worksheet_id"]
    
    def get_authorized_users(self):
        return self.config["authorized_users"]


config = Config()
TELEGRAM_TOKEN = config.get_telegram_token()
SPREADSHEET_ID = config.get_spreadsheet_id()
EXPENSE_WORKSHEET_ID = config.get_expense_worksheet_id()
AUTHORIZED_USERS = config.get_authorized_users()

if __name__ == "__main__":
    print("CREDENTIALS_GOOGLE_PATH", CREDENTIALS_GOOGLE_PATH)
    print("CREDENTIALS_GOOGLE_PATH.exists()", CREDENTIALS_GOOGLE_PATH.exists())

    print("TELEGRAM_TOKEN", TELEGRAM_TOKEN)
    print("SPREADSHEET_ID", SPREADSHEET_ID)
    print("EXPENSE_WORKSHEET_ID", EXPENSE_WORKSHEET_ID)

