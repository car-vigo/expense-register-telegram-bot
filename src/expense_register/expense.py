import gspread

class ExpenseWorksheet:
    def __init__(self, worksheet: gspread.Worksheet):
        self.worksheet = worksheet

    def get_all_expenses(self):
        return self.worksheet.get_all_values()
    
    def get_last_expenses(self, n: int):
        return self.worksheet.get_all_values()[-n:]
    
    


