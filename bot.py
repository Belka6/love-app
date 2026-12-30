import telebot
from telebot import types

TOKEN = "9297885521:AAHE4i8LJGmYN0h9cths96YFvjhc605bnZQ"

bot = telebot.TeleBot(TOKEN)

URL = "https://belka6.github.io/love-app/"


@bot.inline_handler(func=lambda query: True)
def inline_query(query):
    keyboard = types.InlineKeyboardMarkup()

    keyboard.add(
        types.InlineKeyboardButton(
            text="❤️ Открыть признание",
            url=URL
        )
    )

    result = types.InlineQueryResultArticle(
        id="love",
        title="💌 Кое-что для тебя...",
        description="Я приготовил кое-что особенное ❤️",
        input_message_content=types.InputTextMessageContent(
            message_text=(
                "💌 Кое-что для тебя...\n\n"
                "Я приготовил для тебя кое-что особенное.\n"
                "Надеюсь, тебе понравится. ❤️"
            )
        ),
        reply_markup=keyboard
    )

    bot.answer_inline_query(
        query.id,
        [result],
        cache_time=0
    )


print("Love Bot запущен!")
bot.infinity_polling()
