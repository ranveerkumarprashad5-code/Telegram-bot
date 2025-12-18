from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = "8263039305:AAFJ15luXjv0rJ_7btObDRBERIWCEkXnHlc"
ADMIN_ID = 7507344138  # private, never shown

# Welcome message
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Thanks for visiting! Send images, videos, files, or messages here. "
        "After review, valid content will be uploaded to the website."
    )

# Forward everything + auto reply
async def forward_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user

    sender = f"@{user.username}" if user.username else user.first_name

    # Forward original message to admin
    await update.message.forward(chat_id=ADMIN_ID)

    # Send sender info to admin
    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"📨 Sent by: {sender}"
    )

    # Reply to user (processing message)
    await update.message.reply_text(
        "✅ Your submission is being processed by the admin."
    )

# Run bot
app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.ALL, forward_all))

app.run_polling()