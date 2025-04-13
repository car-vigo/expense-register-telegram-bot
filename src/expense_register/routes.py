import re

class Routes:
    REGISTER_EXPENSE = "/register_expense"
    GET_LAST_EXPENSE = "/get_last_expenses"
    BACK = "/back"
    MAIN_MENU = "/main_menu"
    PAYMENT_METHOD = re.compile(r"^PAYMENT:.*")   
    AMOUNT = re.compile(r"^AMOUNT:.*")
    DESCRIPTION = re.compile(r"^DESCRIPTION:.*")
    CANCEL = re.compile(r"^cancel$")
