import os
import random
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("TOKEN")
TRIGGER = "زن آقای ایکس"

recent_users = set()


async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message

    if not msg or not msg.text:
        return

    user = msg.from_user

    if user.is_bot:
        return

    recent_users.add(user.id)

    if TRIGGER not in msg.text:
        return

    eligible = list(recent_users - {user.id})

    if not eligible:
        return

    target_id = random.choice(eligible)

    mention = f'<a href="tg://user?id={target_id}">@{target_id}</a>'

    await msg.reply_text(
        mention,
        parse_mode="HTML",
        disable_web_page_preview=True
    )


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, on_message)
    )

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
