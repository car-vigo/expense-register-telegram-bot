from telegram import Update, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler, CallbackContext
from config import CREDENTIALS_GOOGLE_PATH, TELEGRAM_TOKEN, SPREADSHEET_ID, EXPENSE_WORKSHEET_ID
from constants import PaymentMethod
from sheet_service import SpreadSheetService
from expense import ExpenseWorksheet
from menu_template import MenuTemplate
from routes import Routes
spread_sheet_service = SpreadSheetService(str(CREDENTIALS_GOOGLE_PATH))  
worksheet = spread_sheet_service.get_worksheet_by_id(SPREADSHEET_ID, EXPENSE_WORKSHEET_ID)
expense_worksheet = ExpenseWorksheet(worksheet)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    view_text, keyboard = MenuTemplate.get_main_menu()
    await update.message.reply_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))

async def register_expense(update: Update, context: CallbackContext) -> None:
    view_text, keyboard = MenuTemplate.get_register_expense_view()
    await update.callback_query.answer()
    await update.callback_query.message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))

async def register_payment_method(update: Update, context: CallbackContext) -> None:
    view_text, keyboard = MenuTemplate.get_register_payment_method_view(PaymentMethod)
    await update.callback_query.answer()
    await update.callback_query.message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))

async def register_amount(update: Update, context: CallbackContext) -> None:
    view_text, keyboard = MenuTemplate.get_register_amount_menu()
    await update.callback_query.answer()
    await update.callback_query.message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))

async def register_description(update: Update, context: CallbackContext) -> None:
    view_text, keyboard = MenuTemplate.get_register_description_menu()
    await update.callback_query.answer()
    await update.callback_query.message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))





async def get_last_expense(update: Update, context: CallbackContext) -> None:
    last_expenses = expense_worksheet.get_last_expenses(10)
    message = update.callback_query.message
    view_text, keyboard = MenuTemplate.get_expense_view_from_table(last_expenses)
    await update.callback_query.answer()
    await message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))

async def back(update: Update, context: CallbackContext) -> None:
    view_text, keyboard = MenuTemplate.get_main_menu()
    await update.callback_query.answer()
    await update.callback_query.message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Displays info on how to use the bot."""
    await update.message.reply_text(
        "Use /start to test this bot. Use /clear to clear the stored data so that you can see "
        "what happens, if the button data is not available. "
    )

if __name__ == "__main__":
    try:
        application = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

        application.add_handler(CommandHandler("start", start))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CallbackQueryHandler(register_expense, pattern=Routes.REGISTER_EXPENSE))
        application.add_handler(CallbackQueryHandler(register_payment_method, pattern=Routes.PAYMENT_METHOD))
        application.add_handler(CallbackQueryHandler(register_amount, pattern=Routes.AMOUNT))
        application.add_handler(CallbackQueryHandler(register_description, pattern=Routes.DESCRIPTION))
        application.add_handler(CallbackQueryHandler(get_last_expense, pattern=Routes.GET_LAST_EXPENSE))
        application.add_handler(CallbackQueryHandler(back, pattern=Routes.BACK))
        application.run_polling()
    except KeyboardInterrupt:
        print("Bot detenido por el usuario")



