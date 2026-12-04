from pyrogram import filters
from config import OWNER_ID

def register_admin_handlers(app):
    @app.on_message(filters.command("admin") & filters.user(OWNER_ID))
    async def admin_command(client, message):
        await message.reply_text(
            "Admin panel starter\n\n"
            "This safe starter includes owner-only access checks. "
            "Add compliant support or information-management features here."
        )
