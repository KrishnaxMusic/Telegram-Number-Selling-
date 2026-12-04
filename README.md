# TelegramNumberSelling — Safe Pyrogram Starter

This is a basic Python + Pyrogram + MongoDB bot scaffold prepared for Heroku-style deployment.

## Scope
This starter is intentionally limited to general bot functionality. It does **not** include:
- Telegram registration-number sourcing or resale
- OTP collection, interception, or forwarding
- Automated Telegram account registration

## GitHub / Heroku setup

1. Create a private GitHub repository and upload these files.
2. Connect the repository to your Heroku app.
3. Add the following Config Vars in Heroku:

   - `API_ID` — Telegram API ID from my.telegram.org
   - `API_HASH` — Telegram API hash from my.telegram.org
   - `BOT_TOKEN` — token from BotFather
   - `OWNER_ID` — your numeric Telegram user ID
   - `MONGO_DB_URI` — MongoDB connection URI

4. Deploy the `main` branch.
5. In Heroku, enable the `worker` process if it is not started automatically.

## Run locally

```bash
pip install -r requirements.txt
python main.py
```

Keep tokens and database credentials private. Never commit them to GitHub.
