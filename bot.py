from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
import os

TOKEN = "7311205617:AAHABp-RDm3CGkaDHQm_76nFd-C0vm3mW4U"

def start(update: Update, context: CallbackContext):
    update.message.reply_text("Hi! Send me a file or a link to download.")

def download_file(update: Update, context: CallbackContext):
    message = update.message

    if message.document:
        file = message.document.get_file()
        file_name = message.document.file_name
        file.download(custom_path=file_name)
        update.message.reply_text(f"File '{file_name}' downloaded successfully!")
    else:
        update.message.reply_text("Please send a document file to download.")

def main():
    updater = Updater(TOKEN)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.document, download_file))

    updater.start_polling()
    updater.idle()

if _name_ == "_main_":
    main()

