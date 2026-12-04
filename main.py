import logging
from pyrogram import Client
from config import API_ID, API_HASH, BOT_TOKEN
from plugins.start import register_start_handlers
from plugins.admin import register_admin_handlers

logging.basicConfig(level=logging.INFO)

app = Client(
    "telegram_number_selling_safe_starter",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
)

register_start_handlers(app)
register_admin_handlers(app)

if __name__ == "__main__":
    app.run()
