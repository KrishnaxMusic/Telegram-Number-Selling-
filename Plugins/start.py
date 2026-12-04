from pyrogram import filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def register_start_handlers(app):
    @app.on_message(filters.command("start"))
    async def start_command(client, message):
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("Help", callback_data="help")]
        ])
        await message.reply_text(
            "Welcome! This is a general-purpose bot starter. "
            "It does not sell Telegram registration numbers or collect/forward OTPs.",
            reply_markup=keyboard,
        )

    @app.on_callback_query(filters.regex("^help$"))
    async def help_callback(client, query):
        await query.answer()
        await query.message.edit_text(
            "Available command: /start\n"
            "For support, contact the bot owner."
        )
