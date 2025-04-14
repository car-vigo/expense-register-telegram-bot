from telegram import Update, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler, CallbackContext, ConversationHandler, MessageHandler, filters
from expense_register.config import CREDENTIALS_GOOGLE_PATH, TELEGRAM_TOKEN, SPREADSHEET_ID, EXPENSE_WORKSHEET_ID, AUTHORIZED_USERS
from expense_register.constants import PaymentMethod, Message
from expense_register.sheet_service import SpreadSheetService
from expense_register.expense import ExpenseWorksheet
from expense_register.menu_template import MenuTemplate
from expense_register.routes import Routes
spread_sheet_service = SpreadSheetService(str(CREDENTIALS_GOOGLE_PATH))  
worksheet = spread_sheet_service.get_worksheet_by_id(SPREADSHEET_ID, EXPENSE_WORKSHEET_ID)
expense_worksheet = ExpenseWorksheet(worksheet)



SELECTING_PAYMENT_METHOD, TYPING_AMOUNT, TYPING_DESCRIPTION = range(3)
def split_payment_method(payment_method: str) -> str:
    return payment_method.split(':')[1] if ':' in payment_method else payment_method

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.message.from_user.id not in AUTHORIZED_USERS:
        await update.message.reply_text(Message.NOT_AUTHORIZED)
        return
    view_text, keyboard = MenuTemplate.get_main_menu()
    await update.message.reply_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))

async def get_last_expense(update: Update, context: CallbackContext) -> None:
    last_expenses = expense_worksheet.get_last_expenses(10)
    message = update.callback_query.message
    view_text, keyboard = MenuTemplate.get_expense_view_from_table(last_expenses)
    await update.callback_query.answer()
    await message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))


async def register_expense_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data.setdefault('new_expense', {})
    view_text, keyboard = MenuTemplate.get_register_payment_method_view()
    await update.callback_query.answer()
    await update.callback_query.message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))
    return SELECTING_PAYMENT_METHOD

async def register_payment_method(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    selected_method = query.data # Assuming the callback_data is the payment method string
    context.user_data['new_expense']['payment_method'] = split_payment_method(selected_method)
    print(f"Payment method: {context.user_data['new_expense']['payment_method']}")
    
    await query.message.reply_text(Message.AMOUNT)
    return TYPING_AMOUNT

async def register_amount(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    # Replace comma with period to handle both decimal separators
    amount_text = update.message.text.replace(',', '.')
    try:
        amount = float(amount_text)
        if amount <= 0:
            raise ValueError("Amount must be positive")
        context.user_data['new_expense']['amount'] = amount
        await update.message.reply_text(Message.DESCRIPTION)
        return TYPING_DESCRIPTION
    except ValueError:
        await update.message.reply_text(f"{Message.FORMAT_ERROR}. {Message.AMOUNT}")
        return TYPING_AMOUNT


async def register_description(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data['new_expense']['description'] = update.message.text
    print(f"Description: {context.user_data['new_expense']['description']}")

    try:
        expense_data = context.user_data['new_expense']
        expense_worksheet.add_expense(
            payment_method=expense_data['payment_method'],
            amount=expense_data['amount'],
            description=expense_data['description']
        )
        reply_text = Message.REGISTER_DONE + f"\n\n{expense_data['payment_method']} - {expense_data['amount']} - {expense_data['description']}"
        reply_text += f"\n\nSi quieres registrar otro gasto, usa el comando /start"
    except Exception as e:
        print(f"Error saving expense: {e}")
        reply_text = Message.REGISTER_ERROR
    finally:
        context.user_data.pop('new_expense', None)

    await update.message.reply_text(reply_text)
    return ConversationHandler.END


async def back(update: Update, context: CallbackContext) -> None:
    view_text, keyboard = MenuTemplate.get_main_menu()
    await update.callback_query.answer()
    await update.callback_query.message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Displays info on how to use the bot."""
    await update.message.reply_text(
        Message.HELP
    )

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancels and ends the conversation."""
    await update.message.reply_text("Cancelado")
    return ConversationHandler.END

conversation_handler = ConversationHandler(
    entry_points=[CallbackQueryHandler(register_expense_start, pattern=f"^{Routes.REGISTER_EXPENSE}$")],
    states={
        SELECTING_PAYMENT_METHOD: [CallbackQueryHandler(register_payment_method, pattern=Routes.PAYMENT_METHOD)],
        TYPING_AMOUNT: [MessageHandler(filters.TEXT & ~filters.COMMAND, register_amount)],
        TYPING_DESCRIPTION: [MessageHandler(filters.TEXT & ~filters.COMMAND, register_description)],
    },
    fallbacks=[CommandHandler("cancel", cancel)],
)

def main():
    try:
        application = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

        application.add_handler(conversation_handler)

        application.add_handler(CommandHandler("start", start))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CallbackQueryHandler(get_last_expense, pattern=f"^{Routes.GET_LAST_EXPENSE}$"))
        application.add_handler(CallbackQueryHandler(back, pattern=f"^{Routes.BACK}$"))
        application.add_handler(CallbackQueryHandler(cancel, pattern=f"^{Routes.CANCEL}$"))

        application.run_polling()
    except KeyboardInterrupt:
        print("Bot detenido por el usuario")



if __name__ == "__main__":
    main()

