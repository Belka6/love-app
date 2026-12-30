import os
import telebot
from telebot import types

bot = telebot.TeleBot(os.environ['BOT_TOKEN'])
URL = 'https://belka6.github.io/love-app/'

@bot.inline_handler(func=lambda q: True)
def inline(q):
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton('❤️ Открыть признание', url=URL))
    result = types.InlineQueryResultArticle(
        id='love', title='💌 Кое-что для тебя',
        description='Я приготовил кое-что особенное ❤️',
        input_message_content=types.InputTextMessageContent(
            '💌 Кое-что для тебя...\n\nЯ приготовил для тебя кое-что особенное. ❤️'),
        reply_markup=keyboard)
    bot.answer_inline_query(q.id, [result], cache_time=0)

print('Bot started')
bot.infinity_polling()
