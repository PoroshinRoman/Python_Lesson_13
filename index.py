
import telebot
import wikipedia
import re

TOKEN = "8735059569:AAFsuj4WA1tUfc_hBFIGfa_2lVLfGCC2XO8"
# https://web.telegram.org/k/#@Python_Lesson_11_bot
bot = telebot.TeleBot(TOKEN)

wikipedia.set_lang("ru")

@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(
        m.chat.id,
        "Напиши слово — я найду информацию в Wikipedia"
    )

@bot.message_handler(content_types=['text'])
def handle_text(m):
    try:
        query = re.sub(r'[^\w\s]', '', m.text)

        result = wikipedia.summary(query, sentences=5)
        bot.send_message(m.chat.id, result)

    except wikipedia.exceptions.PageError:
        bot.send_message(m.chat.id, "Статья не найдена 😕")

    except wikipedia.exceptions.DisambiguationError as e:
        bot.send_message(
            m.chat.id,
            "Слишком много значений. Уточни запрос:\n" + ", ".join(e.options[:5])
        )

bot.infinity_polling()