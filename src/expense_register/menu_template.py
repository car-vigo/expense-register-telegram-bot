from telegram import InlineKeyboardButton
from expense_register.routes import Routes
from typing import Tuple, List, Sequence
from expense_register.constants import Message, Emoji, PaymentMethod, ColumnsOrder
class MenuTemplate:
    BACK_BUTTON = InlineKeyboardButton("🔙 Volver", callback_data=Routes.BACK)
    @staticmethod
    def get_main_menu() -> Tuple[str, List[InlineKeyboardButton]]:
        view_text = "Menú principal\n\n"
        keyboards = [
            [InlineKeyboardButton("💰 Registrar gasto", callback_data=Routes.REGISTER_EXPENSE)],
            [InlineKeyboardButton("📅 Ver últimos gastos", callback_data=Routes.GET_LAST_EXPENSE)],
        ]
        return view_text, keyboards
    
    @staticmethod
    def get_expense_view_from_table(table: list[list[str]]) -> Tuple[str, List[InlineKeyboardButton]]:
        keyboard = [[MenuTemplate.BACK_BUTTON]]
        view_text = f"{Message.EXPENSE_VIEW}\n\n"
        # Skip the header row
        header = table[0] if table else []
        
        if not table or len(table) <= 1:
            view_text += Message.EXPENSE_VIEW_EMPTY
        else:
            for row in table[1:]:
                # Check if we have enough columns
                if len(row) >= 3:
                    date = row[ColumnsOrder.DATE]
                    description = row[ColumnsOrder.DESCRIPTION]
                    amount = row[ColumnsOrder.AMOUNT]
                    method = row[ColumnsOrder.PAYMENT_METHOD]
                    
                    # Add emojis based on payment method
                    method_emoji = Emoji.CREDIT_CARD if "VISA" in method else Emoji.CASH if "EFECTIVO" in method else Emoji.TRANSFER
                    
                    view_text += f"{method_emoji} {method} : ${amount} - {description}\n"
                else:
                    view_text += f"{Message.FORMAT_ERROR}: {' - '.join(row)}\n"
        
        view_text += f"\n{Message.BACK}"
        return view_text, keyboard
    
    @staticmethod
    def get_register_expense_view() -> Tuple[str, List[InlineKeyboardButton]]:
        keyboard = [[MenuTemplate.BACK_BUTTON]]
        view_text = f"{Message.REGISTER_EXPENSE}\n\n"
        return view_text, keyboard

    @staticmethod
    def get_register_payment_method_view() -> Tuple[str, List[InlineKeyboardButton]]:
        keyboards = []
        payment_methods_view_text = f"{Message.PAYMENT_METHOD}\n\n"
        for payment_method in PaymentMethod.get_all_payment_methods():
            keyboards.append([InlineKeyboardButton(text=payment_method, callback_data=f"PAYMENT:{payment_method}")])
        back_button = [MenuTemplate.BACK_BUTTON]
        keyboards.append(back_button)
        return payment_methods_view_text, keyboards

    @staticmethod
    def get_register_amount_menu() -> Tuple[str, List[InlineKeyboardButton]]:
        keyboard = [[MenuTemplate.BACK_BUTTON]]
        view_text = f"{Message.AMOUNT}\n\n"
        return view_text, keyboard

    @staticmethod
    def get_register_description_menu() -> Tuple[str, List[InlineKeyboardButton]]:
        keyboard = [[MenuTemplate.BACK_BUTTON]]
        view_text = f"{Message.DESCRIPTION}\n\n"
        return view_text, keyboard


