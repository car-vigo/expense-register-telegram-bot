from expense_register.config import GOOGLE_CREDENTIALS, SPREADSHEET_ID, EXPENSE_WORKSHEET_ID
import gspread
from google.oauth2.service_account import Credentials


SCOPE = [
    "https://www.googleapis.com/auth/spreadsheets",
]

class SpreadSheetService:
    def __init__(self, credentials_info: dict):
        self.credentials = Credentials.from_service_account_info(credentials_info, scopes=SCOPE)
        self.client = gspread.authorize(self.credentials)
        self.spreadsheets : dict[str, gspread.Spreadsheet] = {}
    
    def get_spreadsheet_by_id(self, spreadsheet_id: str):
        if spreadsheet_id in self.spreadsheets:
            return self.spreadsheets[spreadsheet_id]
        spreadsheet = self.client.open_by_key(spreadsheet_id)
        self.spreadsheets[spreadsheet_id] = spreadsheet
        return spreadsheet
    
    def get_worksheets(self, spreadsheet_id: str) -> list[gspread.Worksheet]:
        spreadsheet = self.get_spreadsheet_by_id(spreadsheet_id)
        return spreadsheet.worksheets()
    
    def get_worksheet_by_id(self, spreadsheet_id: str, worksheet_id: int) -> gspread.Worksheet:
        worksheets = self.get_worksheets(spreadsheet_id)
        for worksheet in worksheets:
            if worksheet.id == worksheet_id:
                print(worksheet.title)
                return worksheet
        raise ValueError(f"Worksheet with id {worksheet_id} not found")
    
if __name__ == "__main__":
    spread_sheet_service = SpreadSheetService(GOOGLE_CREDENTIALS)
    worksheet = spread_sheet_service.get_worksheet_by_id(SPREADSHEET_ID, EXPENSE_WORKSHEET_ID)
    print(worksheet.get_all_values())



