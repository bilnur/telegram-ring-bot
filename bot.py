import telebot
import os
import math
import time  # ✅ ИСПРАВЛЕНО!

# ✅ ТЕСТОВЫЙ ТОКЕН (замените на свой!)
TOKEN = os.getenv('BOT_TOKEN', '1234567890:ABCdefGhIJKlmNoPQRsTUVwxyz')
print(f"🔍 Используется токен: {TOKEN[:10]}...{TOKEN[-10:]}")

try:
    bot = telebot.TeleBot(TOKEN)
    bot_info = bot.get_me()
    print(f"✅ Бот [{bot_info.username}] готов!")
except Exception as e:
    print(f"❌ ОШИБКА ТОКЕНА: {e}")
    print("1. Проверьте BOT_TOKEN в Railway Variables")
    print("2. @BotFather → /mybots → API Token")
    print("3. Токен: 1234567890:ABC... (46 символов)")
    while True:
        time.sleep(60)

h, k = 63, 424
r_outer, r_inner = 15.4, 27.9

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🚀 Бот работает!\nx0 Dl (x0/2)")

@bot.message_handler(content_types=['text'])
def calc(message):
    try:
        x0_in, dl = map(float, message.text.split())
        x0 = x0_in / 2
        d = abs(x0 - h)
        
        if d > r_inner:
            bot.reply_to(message, f"❌ Нет\nd={d:.1f}")
        else:
            hi = math.sqrt(r_inner**2 - d**2)
            idi, iui = k-hi, k+hi
            
            if d <= r_outer:
                ho = math.sqrt(r_outer**2 - d**2)
                odo, ouo = k-ho, k+ho
                rs1, re1 = idi, odo
                rs2, re2 = ouo, iui
                ring = f"[{rs1:.1f}…{re1:.1f}]∪[{rs2:.1f}…{re2:.1f}]"
            else:
                ring = f"[внеш: {idi:.1f}…{iui:.1f}]"
            
            ok = rs1 <= dl <= re1 or (rs2 <= dl <= re2 and rs2 > 0)
            status = "✅ ДА!" if ok else "❌ НЕТ!"
            
            bot.reply_to(message, f"{status}\nx0={x0_in}→{x0:.1f}\nd={d:.1f}\nDl={dl}\n{ring}")
    except:
        bot.reply_to(message, "❌ x0 Dl")

print("🚀 Railway бот запущен!")
while True:
    try:
        bot.polling(none_stop=True, interval=3, timeout=60)
    except Exception as e:
        print(f"⚠️ {e}")
        time.sleep(10)
