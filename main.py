# notebook sotuv bolimi, notebook nomi,narxi, xotirasi.Flask
# telegram bot ,translate 5 tilga 
# python kolga mavzulariga 5 ta amaliy ish xar xil.
# N1
import telebot
import requests
import time

from telebot import types

TOKEN = "9254839719:AAGaJjOHP42qasBP2op9eYv2jO4if6f1Vd8"

bot = telebot.TeleBot(TOKEN)

user_language = {}

languages = {
    "🇺🇿 O'zbekcha": "uz",
    "🇷🇺 Ruscha": "ru",
    "🇬🇧 Inglizcha": "en",
    "🇹🇷 Turkcha": "tr",
    "🇸🇦 Arabcha": "ar"
}


# TARJIMA FUNKSIYASI
def translate_text(text, target):

    if target == "uz":
        return text

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"uz|{target}"
    }

    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    if data.get("responseStatus") != 200:
        raise Exception(data.get("responseDetails", "Tarjima xatosi"))

    result = data["responseData"]["translatedText"]

    return result


# START
@bot.message_handler(commands=['start'])
def start(message):

    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True,
        row_width=2
    )

    for lang in languages:
        markup.add(types.KeyboardButton(lang))

    bot.send_message(
        message.chat.id,
        "🌍 TRANSLATE BOT\n\n"
        "Tarjima tilini tanlang:",
        reply_markup=markup
    )


# TIL TANLASH
@bot.message_handler(
    func=lambda m: m.text in languages
)
def choose_language(message):

    user_language[message.chat.id] = languages[message.text]

    bot.send_message(
        message.chat.id,
        f"✅ {message.text} tanlandi!\n\n"
        "O'zbek tilida matn yuboring."
    )


# MATNNI TARJIMA QILISH
@bot.message_handler(content_types=['text'])
def translate(message):

    chat_id = message.chat.id
    text = message.text.strip()

    if text.startswith('/'):
        return

    if chat_id not in user_language:
        bot.send_message(
            chat_id,
            "Avval /start orqali tilni tanlang."
        )
        return

    target = user_language[chat_id]

    bot.send_chat_action(chat_id, 'typing')

    try:

        result = translate_text(text, target)

        bot.send_message(
            chat_id,
            "🌍 TARJIMA NATIJASI:\n\n" + result
        )

    except Exception as e:

        print("XATO:", repr(e))

        bot.send_message(
            chat_id,
            "❌ Tarjima xizmati ishlamadi.\n"
            "Internet yoki API limitini tekshiring."
        )


print("TRANSLATE BOT ISHGA TUSHDI!")

bot.infinity_polling(skip_pending=True)
# N2
