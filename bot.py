import os
import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler,
    MessageHandler, ContextTypes, filters
)

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

keyboard = [
    ["💰 My Wallet", "📺 Watch Ads"],
    ["📅 Daily Tasks", "👥 Invite Friends"],
    ["💸 Request Withdrawal", "🆘 Support"]
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    await update.message.reply_text(
        f"Welcome to Dyaa Cash 💎\n\n"
        f"Hello {user.first_name}!\n"
        "Choose a service:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard, resize_keyboard=True
        )
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    responses = {
        "💰 My Wallet": "Your balance: $0.00 💰",
        "📺 Watch Ads": "No ads available yet. 📺",
        "📅 Daily Tasks": "Daily tasks coming soon. 📅",
        "👥 Invite Friends": "Invite your friends and earn rewards! 👥",
        "💸 Request Withdrawal": "Minimum withdrawal: $10 💸",
        "🆘 Support": "Contact Dyaa Cash support. 💎"
    }

    await update.message.reply_text(
        responses.get(text, "Welcome to Dyaa Cash 💎")
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, menu))

    print("Dyaa Cash is running!")
    app.run_polling()

if __name__ == "__main__":
    main()
