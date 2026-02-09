import telebot
import os
from dotenv import load_dotenv
import re
from downloadUrl import download

load_dotenv()
API_TOKEN = os.environ.get("API_TOKEN")

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=["start", "help"])
def start(message):
    first_name = message.chat.first_name
    bot.reply_to(message,f"""درود {first_name} جان👋
خوش اومدی به این ربات❤
لینک مورد نظرت رو بفرست تا من برات دانلود کنم...""")
    

pattern = re.compile(r"https?:\/\/[^\s]+\.(zip|rar|7z|exe|msi|apk|iso|pdf|mp3|mp4|mkv|avi|tar|gz|jpg|jpeg|png|webp|gif|bmp|svg)(\?[^\s]+)?")

limit = 10 * 1024 * 1024

@bot.message_handler(func= lambda message : pattern.fullmatch(message.text))
def download_url(message):
    url = message.text
    try:
        file_path = download(url,limit)
        bot.send_chat_action(message.chat.id,"upload_document")
        bot.send_document(chat_id = message.chat.id, reply_to_message_id = message.id,
        document=open(file_path, "rb"), caption= url.split('/')[-1])
        os.remove(file_path)
        bot.reply_to(message, "فایل با موفقیت ارسال شد!")
    except Exception as e :
        bot.send_message(message.chat.id,e)

@bot.message_handler(func= lambda message : True)
def invalid_url(message):
    bot.send_message(message.chat.id,"لینک نامعتبر")

bot.infinity_polling()


# limit size
# layouts
# check validation of url
# show speed and percent