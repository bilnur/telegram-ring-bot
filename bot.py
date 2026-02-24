import telebot
import os
import math
import time

TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

h, k = 63, 424
r_outer, r_inner = 15.4, 27.9

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🔍 x0 Dl (x0/2)")

@bot.message_handler(content_types=['text'])
def calc(message):
    try:
        x0_in, dl = map(float, message.text.split())
        x0 = x0_in / 2
        d = abs(x0 - h)
        
        print(f"DEBUG: x0_in={x0_in}, x0={x0}, d={d}, dl={dl}")
        
        if d > r_inner:
            bot.reply_to(message, f"❌ Нет\nd={d:.1f}")
            return
        
        # ВСЕГДА считаем внутренний
        hi = math.sqrt(r_inner**2 - d**2)
        idi, iui = k-hi, k+hi
        
        if d <= r_outer:  # Полное кольцо
            ho = math.sqrt(r_outer**2 - d**2)
            odo, ouo = k-ho, k+ho
            # ✅ ПРАВИЛЬНЫЕ границы
            ring_down = idi, odo   # [inner_down...outer_down]
            ring_up = ouo, iui     # [outer_up...inner_up]
            ring_text = f"[{idi:.1f}…{odo:.1f}]∪[{ouo:.1f}…{iui:.1f}]"
            in_ring = (idi <= dl <= odo) or (ouo <= dl <= iui)
        else:  # Только внешнее кольцо
            ring_down = idi, iui
            ring_text = f"[внеш: {idi:.1f}…{iui:.1f}]"
            in_ring = idi <= dl <= iui
        
        status = "✅ ДА!" if in_ring else "❌ НЕТ!"
        bot.reply_to(message, f"{status}\nx0={x0_in}→{x0:.1f}\nd={d:.1f}\nDl={dl}\n{ring_text}")
        
    except Exception as e:
        print(f"ОШИБКА: {e}")
        bot.reply_to(message, "❌ x0 Dl")

print("🚀 Бот запущен!")
bot.polling(none_stop=True)
