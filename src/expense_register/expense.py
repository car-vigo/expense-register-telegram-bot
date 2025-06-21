import gspread
from datetime import datetime
from gspread.utils import ValueInputOption
from expense_register.constants import ColumnsOrder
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
        
        num_columns = len([attr for attr in dir(ColumnsOrder) if not attr.startswith('__')])
        row_data = [None] * num_columns

        row_data[ColumnsOrder.DATE] = today
        row_data[ColumnsOrder.DESCRIPTION] = description
        row_data[ColumnsOrder.AMOUNT] = amount
        row_data[ColumnsOrder.PAYMENT_METHOD] = payment_method
        
        self.worksheet.append_row(row_data,value_input_option=ValueInputOption.user_entered)
