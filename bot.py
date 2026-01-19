import telebot

# -----------------------------
# 1. BOT TOKEN (BotFather-dan oling)
TOKEN = '8466197389:AAErqscPUVHSRy8GESsXDfGkHh7C7gGYNFc'
bot = telebot.TeleBot(TOKEN)
# -----------------------------

# 2. Kino kodlari va fayllar (Telegram file_id yoki link)
# Misol uchun: 'K101': 'file_id_telegram'
kino_kodlari = {
    '101': 'BAACAgIAAxkBAAMQaW5GoLZ5YwHtSTV7-U9RBJoa7IIAApBzAAJunMFLAbefEKNWikE4BA', #kiyber hujum
    '744': 'BAACAgQAAxkBAAMeaW5LhrheKiGNFnIS7wnlXZrvYW0AAhYTAAIg8_lR1ilRDNtHDvc4BA', #og'a inilar
    '976': 'BAACAgQAAxkBAAMiaW5MOfGyCwbV2WGwUFxfOoTJcHgAAgkXAAJWr1hSyWIO-8O9kvQ4BA', #hamrohlar
    '7453': 'BAACAgIAAxkBAAMqaW5NUZfajXSk04uwd0ZRjNb1p3IAAmCPAAJBRaFJLlFpCV3m7m04BA', #halokat
    '7364': 'BAACAgIAAxkBAAMsaW5OXl1ZTi2xFo8J_LBiRLg8nBwAAj55AAJfTGlI_JTUJ5NEsKM4BA', #otish nuqtasi 1-qism
    '7364': 'BAACAgIAAxkBAAMuaW5OulGnV2L23DzY48Uk3xr6vnAAAk55AAJfTGlIgJwZulwHbfQ4BA', # otish nuqtasi 2- qism
}

# -----------------------------
# /start buyrug'i
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Assalomualeykum! 🎬\nIltimos, kino kodini kiriting!"
    )

# -----------------------------
# Foydalanuvchi xabarini qabul qilish
@bot.message_handler(func=lambda message: True)
def send_kino(message):
    kod = message.text.strip()  # bo'sh joyni olib tashlash
    if kod in kino_kodlari:
        file_id = kino_kodlari[kod]
        # Telegram orqali video yuborish
        bot.send_video(message.chat.id, file_id, caption=f"{kod}-kodli kino.")
    else:
        bot.send_message(
            message.chat.id,
            "⚠ Kod noto‘g‘ri yoki mavjud emas.\nIltimos, qayta urinib ko‘ring."
        )

# -----------------------------
# Botni ishga tushirish
print("Bot ishlayapti...")
bot.infinity_polling()
