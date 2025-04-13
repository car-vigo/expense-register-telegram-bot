from telegram import Update, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler, CallbackContext, ConversationHandler, MessageHandler, filters
from expense_register.config import CREDENTIALS_GOOGLE_PATH, TELEGRAM_TOKEN, SPREADSHEET_ID, EXPENSE_WORKSHEET_ID
from expense_register.constants import PaymentMethod, Message
from expense_register.sheet_service import SpreadSheetService
from expense_register.expense import ExpenseWorksheet
from expense_register.menu_template import MenuTemplate
from expense_register.routes import Routes
spread_sheet_service = SpreadSheetService(str(CREDENTIALS_GOOGLE_PATH))  
worksheet = spread_sheet_service.get_worksheet_by_id(SPREADSHEET_ID, EXPENSE_WORKSHEET_ID)
expense_worksheet = ExpenseWorksheet(worksheet)

SELECTING_PAYMENT_METHOD, TYPING_AMOUNT, TYPING_DESCRIPTION = range(3)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    view_text, keyboard = MenuTemplate.get_main_menu()
    await update.message.reply_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))

async def get_last_expense(update: Update, context: CallbackContext) -> None:
    last_expenses = expense_worksheet.get_last_expenses(10)
    message = update.callback_query.message
    view_text, keyboard = MenuTemplate.get_expense_view_from_table(last_expenses)
    await update.callback_query.answer()
    await message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))


async def register_expense(update: Update, context: CallbackContext) -> None:
    message = update.callback_query.message
    view_text, keyboard = MenuTemplate.get_register_payment_method_view()
    print(view_text)
    print(keyboard)
    await update.callback_query.answer()
    await message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))
    return SELECTING_PAYMENT_METHOD

async def register_payment_method(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    view_text, keyboard = MenuTemplate.get_register_payment_method_view(PaymentMethod)
    await update.callback_query.answer()
    await update.callback_query.message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))
    return TYPING_AMOUNT

async def register_amount(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    view_text, keyboard = MenuTemplate.get_register_amount_menu()
    await update.callback_query.answer()
    await update.callback_query.message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))
    return TYPING_DESCRIPTION

async def register_description(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    view_text, keyboard = MenuTemplate.get_register_description_menu()
    await update.callback_query.answer()
    await update.callback_query.message.edit_text(view_text, reply_markup=InlineKeyboardMarkup(keyboard))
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
    entry_points=[CommandHandler("register", register_expense)],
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

        application.add_handler(CommandHandler("start", start))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CallbackQueryHandler(register_expense, pattern=Routes.REGISTER_EXPENSE))
        application.add_handler(CallbackQueryHandler(register_payment_method, pattern=Routes.PAYMENT_METHOD))
        application.add_handler(CallbackQueryHandler(register_amount, pattern=Routes.AMOUNT))
        application.add_handler(CallbackQueryHandler(register_description, pattern=Routes.DESCRIPTION))
        application.add_handler(CallbackQueryHandler(get_last_expense, pattern=Routes.GET_LAST_EXPENSE))
        application.add_handler(CallbackQueryHandler(back, pattern=Routes.BACK))
        application.add_handler(conversation_handler)
        application.add_handler(CallbackQueryHandler(cancel, pattern=Routes.CANCEL))
        application.run_polling()
    except KeyboardInterrupt:
        print("Bot detenido por el usuario")



if __name__ == "__main__":
    main()

