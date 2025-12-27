from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters
import requests

BOT_TOKEN = "8579740721:AAGMrQJo50GzcIRZ2wvUGPWAuY5PeU3UcMw"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Send Terabox link 🔗\nI will generate a download link"
    )

async def get_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text

    await update.message.reply_text("Processing... ⏳")

    try:
        # Example API (you must replace with working extractor)
        api = f"https://terabox-downloader-api.example/api?url={url}"
        res = requests.get(api).json()

        download_url = res["download"]

        await update.message.reply_text(
            f"✅ Download Link:\n{download_url}"
        )

    except:
        await update.message.reply_text(
            "❌ Failed to generate link"
        )

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_link))
app.run_polling()
