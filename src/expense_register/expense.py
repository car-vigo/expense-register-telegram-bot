import gspread
from datetime import datetime
from gspread.utils import ValueInputOption
class ExpenseWorksheet:
    def __init__(self, worksheet: gspread.Worksheet):
        self.worksheet = worksheet

    def get_all_expenses(self):
        return self.worksheet.get_all_values()
    
    def get_last_expenses(self, n: int):
        all_values = self.worksheet.get_all_values()
        if len(all_values) <= 1:
             return []
        return all_values[-n:]
    
    def get_expense_by_payment_method(self, payment_method: str):
        all_values = self.worksheet.get_all_values()
        if len(all_values) <= 1:
            return []
        return [row for row in all_values[1:] if row[0] == payment_method]
    

    def add_expense(self, payment_method: str, amount: float, description: str):
        today = datetime.now().strftime("%d-%m")
        self.worksheet.append_row([today, payment_method, amount, description],value_input_option=ValueInputOption.user_entered)
