import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🚗 Get Vehicle Info", callback_data="vehicle")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("🔥 DARK SHADOW VEHICLE BOT 🔥\n\nClick below:", reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "vehicle":
        await query.edit_message_text("Send the **vehicle number** (MH12AB1234):")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if len(text) < 6:
        await update.message.reply_text("❌ Invalid number!")
        return
    response = f"""
DARK SHADOW RESULT:
Vehicle: {text}
Owner: Unknown
Model: Fetch API here
"""
    await update.message.reply_text(response)

async def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    print("BOT LIVE ON RENDER...")
    await app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
