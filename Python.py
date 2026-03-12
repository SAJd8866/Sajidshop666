from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "YOUR_BOT_TOKEN"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    menu = [
        ["🛍 Shop Now"],
        ["📦 My Orders", "👤 Profile"],
        ["💰 Add Balance", "🎁 Referral"],
        ["🎰 Lucky Spin"],
        ["📥 Download Files"],
        ["📖 How to Use"],
        ["📞 Support"]
    ]

    keyboard = ReplyKeyboardMarkup(menu, resize_keyboard=True)

    await update.message.reply_text(
"""🚀 Welcome to Gaming Store

⚡ Instant Delivery
🔒 Secure Payment
💰 Best Prices

👉 Tap Shop Now to Start
""",
        reply_markup=keyboard
    )


async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    if text == "🛍 Shop Now":
        await update.message.reply_text("🛒 Store Open")

    elif text == "📦 My Orders":
        await update.message.reply_text("📦 Your Orders")

    elif text == "👤 Profile":
        await update.message.reply_text("👤 Profile Section")

    elif text == "💰 Add Balance":
        await update.message.reply_text("💰 Send payment screenshot")

    elif text == "🎁 Referral":
        await update.message.reply_text("🎁 Referral System")

    elif text == "🎰 Lucky Spin":
        await update.message.reply_text("🎰 Spin Game")

    elif text == "📥 Download Files":
        await update.message.reply_text("📥 Files Section")

    elif text == "📖 How to Use":
        await update.message.reply_text("📖 Bot Guide")

    elif text == "📞 Support":
        await update.message.reply_text("📞 Contact Admin")


def main():

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message))

    print("Bot Started ✅")

    app.run_polling()


if name == "main":
    main()