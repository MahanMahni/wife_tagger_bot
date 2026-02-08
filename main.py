import os
import random
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    ContextTypes,
    filters
)

# Config
# ====================================
Token = os.getenv('Token')
TRIGGER = 'زن آقای ایکس'
# ====================================

# store recently chatted users
recent_users = set()



async def on_message(update: Update, contex: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    if not msg or not msg.text:
        return

    # message sender
    user = msg.from_user

    # ignor bots
    if user.is_bot:
        return

    # collect recently chatted users
    recent_users.add(user.id)

    # check trigger
    if TRIGGER not in msg.text:
        return

    # exclude sender
    eligible = list(recent_users - {user.id})
    if not eligible:
        return

    target_id = rendom.choice(eligible)

    # telegram tag
    mention = f'<a href="tg://user?id={target_id}">@{str(target_id)}</a>'

    await msg.reply_text(
        mention,
        parse_mode="HTML",
        disable_web_page_preview=True
    )


def main():
    app = ApplicationBuilder().token(Token).build()

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, on_message)
    )

    print("Bot is running... ")
    app.run_polling()


if __name__ == "__main__":
    main()

