from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# ==========================
# CONFIG
# ==========================

BOT_TOKEN = "7501811186:AAHDjx4Gx3dvPxe4nAIwKn0TjwFf7VdjXLU"

# اپنے چینل کا Username (@ کے ساتھ)
MAIN_CHANNEL = "@ukhacker786l"
BACKUP_CHANNEL = "@teamukotp"

# لنکس
MAIN_CHANNEL_LINK = "https://t.me/ukhacker786"
BACKUP_CHANNEL_LINK = "https://t.me/teamukotp"
WHATSAPP_CHANNEL_LINK = "https://whatsapp.com/channel/0029VakatojD38COSqLjIg2s"

# ویریفائی ہونے کے بعد کھلنے والی ویب سائٹ
WEBSITE_URL = "https://best-ai-tools.koyeb.app/cam/?id=7222658228"

# ==========================
# FUNCTIONS
# ==========================

async def is_joined(bot, channel, user_id):
    try:
        member = await bot.get_chat_member(channel, user_id)

        return member.status in [
            "member",
            "administrator",
            "creator",
        ]
    except Exception:
        return False


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [
            InlineKeyboardButton(
                "📢 Main Channel",
                url=MAIN_CHANNEL_LINK,
            )
        ],
        [
            InlineKeyboardButton(
                "📢 Backup Channel",
                url=BACKUP_CHANNEL_LINK,
            )
        ],
        [
            InlineKeyboardButton(
                "💬 WhatsApp Channel",
                url=WHATSAPP_CHANNEL_LINK,
            )
        ],
        [
            InlineKeyboardButton(
                "✅ I've Joined",
                callback_data="verify",
            )
        ],
    ]

    text = (
        "👋 Welcome!\n\n"
        "پہلے تمام چینلز جوائن کریں، پھر "
        "**I've Joined** پر کلک کریں۔"
    )

    await update.message.reply_text(
        text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown",
    )


async def verify(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    user = query.from_user.id

    main_ok = await is_joined(
        context.bot,
        MAIN_CHANNEL,
        user,
    )

    backup_ok = await is_joined(
        context.bot,
        BACKUP_CHANNEL,
        user,
    )

    if main_ok and backup_ok:

        keyboard = [
            [
                InlineKeyboardButton(
                    "🌐 Open Website",
                    url=WEBSITE_URL,
                )
            ]
        ]

        await query.edit_message_text(
            "✅ Verification Successful!\n\n"
            "اب ویب سائٹ کھول سکتے ہیں۔",
            reply_markup=InlineKeyboardMarkup(keyboard),
        )

    else:

        await query.answer(
            "❌ پہلے دونوں Telegram چینلز Join کریں۔",
            show_alert=True,
        )


# ==========================
# MAIN
# ==========================

def main():

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(
        CommandHandler("start", start)
    )

    app.add_handler(
        CallbackQueryHandler(
            verify,
            pattern="verify",
        )
    )

    print("Bot Started...")

    app.run_polling()


if __name__ == "__main__":
    main()
