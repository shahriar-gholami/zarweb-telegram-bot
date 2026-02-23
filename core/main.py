import telebot
import os
from dotenv import load_dotenv
import json

load_dotenv()  # این خط مهمه

API_TOKEN = os.environ.get("API_TOKEN")

bot = telebot.TeleBot(API_TOKEN)

# تعریف یک Message Handler برای دریافت پیام‌های متنی
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.send_message(message.chat.id, 
                 json.dumps(message.chat.__dict__,indent=4,ensure_ascii=False))


# شروع polling برای دریافت پیام‌ها
bot.infinity_polling()