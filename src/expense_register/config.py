from pathlib import Path
import json
import os
from dotenv import load_dotenv

BASE_DIR = Path(__file__).parent.parent.parent

# Load environment variables from .env file
dotenv_path = BASE_DIR / ".env"
load_dotenv(dotenv_path=dotenv_path)


class Config:
    def get_telegram_token(self):
        return os.getenv("TELEGRAM_TOKEN")

    def get_spreadsheet_id(self):
        return os.getenv("SPREADSHEET_ID")

    def get_expense_worksheet_id(self):
        worksheet_id = os.getenv("EXPENSE_WORKSHEET_ID")
        if worksheet_id and worksheet_id.isdigit():
            return int(worksheet_id)
        return None

    def get_authorized_users(self):
        auth_users_str = os.getenv("AUTHORIZED_USERS")
        if auth_users_str:
            return [int(user.strip()) for user in auth_users_str.split(",")]
        return []

    def get_google_credentials(self):
        creds_json_str = os.getenv("GOOGLE_CREDENTIALS_JSON")
        if creds_json_str:
            try:
                return json.loads(creds_json_str)
            except json.JSONDecodeError:
                print("Error: GOOGLE_CREDENTIALS_JSON is not a valid JSON string.")
                return None
        return None


config = Config()
TELEGRAM_TOKEN = config.get_telegram_token()
SPREADSHEET_ID = config.get_spreadsheet_id()
EXPENSE_WORKSHEET_ID = config.get_expense_worksheet_id()
AUTHORIZED_USERS = config.get_authorized_users()
GOOGLE_CREDENTIALS = config.get_google_credentials()

if __name__ == "__main__":
    print("TELEGRAM_TOKEN:", TELEGRAM_TOKEN)
    print("SPREADSHEET_ID:", SPREADSHEET_ID)
    print("EXPENSE_WORKSHEET_ID:", EXPENSE_WORKSHEET_ID)
    print("AUTHORIZED_USERS:", AUTHORIZED_USERS)
    google_creds_status = "set" if GOOGLE_CREDENTIALS is not None else "not set"
    print(f"GOOGLE_CREDENTIALS is {google_creds_status}")
    print("GOOGLE_CREDENTIALS:", GOOGLE_CREDENTIALS)

